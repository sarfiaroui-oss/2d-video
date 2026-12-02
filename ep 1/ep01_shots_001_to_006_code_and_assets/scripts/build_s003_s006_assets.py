import os, shutil, subprocess, json
from pathlib import Path
from collections import deque
import numpy as np
from PIL import Image, ImageDraw, ImageFont

TOOL_GEN = Path("/working_dir/c_d43f0df80bf06fa4/user_uploaded_files/ttl=63d/tool_generated")
ROOT = Path("assets/ep01_kaale_kuan")
AUDIO_DIR = ROOT / "audio"
RHUBARB_DIR = ROOT / "rhubarb"
BG_DIR = ROOT / "bgs"
BUILD_DIR = Path("build/ep01_s003_s006")
for d in [AUDIO_DIR, RHUBARB_DIR, BG_DIR, BUILD_DIR,
          ROOT/"s003_sprites", ROOT/"s004_sprites", ROOT/"s005_sprites"]:
    d.mkdir(parents=True, exist_ok=True)

# 1. Copy WAVs and run Rhubarb Lip Sync
wav_names = [
    "ep01_s003_kaka",
    "ep01_s004_bunty", "ep01_s004_kaka",
    "ep01_s005_priya", "ep01_s005_pappu",
    "ep01_s006_kaka", "ep01_s006_aarav",
]
for name in wav_names:
    src = TOOL_GEN / f"{name}.wav"
    dst = AUDIO_DIR / f"{name}.wav"
    shutil.copy2(src, dst)
    out_json = RHUBARB_DIR / f"{name}.json"
    if not out_json.exists():
        # Convert to 16kHz mono PCM wav for Rhubarb if needed, or run directly
        tmp_wav = BUILD_DIR / f"{name}_16k.wav"
        subprocess.run(["ffmpeg", "-y", "-i", str(dst), "-ar", "16000", "-ac", "1", "-c:a", "pcm_s16le", str(tmp_wav)],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["/home/spark/.local/bin/rhubarb", "-r", "phonetic", "-f", "json", "-o", str(out_json), str(tmp_wav)],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    data = json.loads(out_json.read_text())
    print(f"[AUDIO+RHUBARB] {name}: {data['metadata']['duration']:.2f}s, {len(data['mouthCues'])} cues")

# 2. Prepare Backgrounds (resize to 1280x720, clean bottom-right corner sparkle watermark if any)
def prep_bg(src_name, dst_path):
    im = Image.open(TOOL_GEN / src_name).convert("RGB")
    # Crop 4% margins slightly to remove any corner watermark cleanly while keeping 16:9
    w, h = im.size
    im = im.crop((int(w*0.0), int(h*0.0), int(w*0.97), int(h*0.97)))
    im = im.resize((1280, 720), Image.Resampling.LANCZOS)
    im.save(dst_path)
    print(f"[BG] Saved {dst_path} ({im.size})")

prep_bg("watermarked_img_8875526278866919467.png", BG_DIR / "CITY_STREET_OUTSIDE.png")
# For SUV_INTERIOR, keep full framing (just clean bottom-right sparkle via local patch)
suv_bg = Image.open(TOOL_GEN / "watermarked_img_12231328201114249655.png").convert("RGB")
suv_bg = suv_bg.resize((1280, 720), Image.Resampling.LANCZOS)
# Clean tiny sparkle at bottom-right (around x=1120..1230, y=580..650 -> dark dashboard blue)
arr = np.array(suv_bg)
# Sample nearby clean dark dashboard color around y=620, x=1080
patch_col = np.median(arr[610:635, 1070:1100], axis=(0,1)).astype(np.uint8)
# Only replace bright sparkle pixels in that small box (1135..1215, 580..655)
sub = arr[580:655, 1135:1215]
bright = (sub[:,:,0] > 100) & (sub[:,:,1] > 100) & (sub[:,:,2] > 110)
sub[bright] = patch_col
arr[580:655, 1135:1215] = sub
Image.fromarray(arr).save(BG_DIR / "SUV_INTERIOR_S006.png")
print(f"[BG] Saved {BG_DIR / 'SUV_INTERIOR_S006.png'} (1280x720, corner cleaned)")

# 3. Border Flood-Fill Alpha Extraction
def extract_sprite(img_rgb, box=None, interior_thresh=249):
    if box is not None:
        crop = img_rgb.crop(box).convert("RGBA")
    else:
        crop = img_rgb.convert("RGBA")
    arr = np.array(crop)
    h, w, _ = arr.shape
    r, g, b = arr[:,:,0].astype(int), arr[:,:,1].astype(int), arr[:,:,2].astype(int)
    is_white = (r > 238) & (g > 238) & (b > 238) & (np.abs(r-g) < 14) & (np.abs(g-b) < 14)
    visited = np.zeros((h, w), dtype=bool)
    q = deque()
    for x in range(w):
        if is_white[0, x]: visited[0, x] = True; q.append((0, x))
        if is_white[h-1, x]: visited[h-1, x] = True; q.append((h-1, x))
    for y in range(h):
        if is_white[y, 0]: visited[y, 0] = True; q.append((y, 0))
        if is_white[y, w-1]: visited[y, w-1] = True; q.append((y, w-1))
    while q:
        cy, cx = q.popleft()
        for dy, dx in ((-1,0),(1,0),(0,-1),(0,1)):
            ny, nx = cy+dy, cx+dx
            if 0 <= ny < h and 0 <= nx < w and not visited[ny, nx] and is_white[ny, nx]:
                visited[ny, nx] = True
                q.append((ny, nx))
    alpha = np.where(visited, 0, 255).astype(np.uint8)
    # Softly remove 1px white halo adjacent to background
    from scipy.ndimage import binary_dilation
    border_adj = binary_dilation(visited, iterations=1) & (~visited)
    halo = border_adj & (r > 210) & (g > 210) & (b > 210)
    alpha[halo] = 0
    # Remove strictly pure-white trapped holes (like between legs/arms) while preserving white pants/eyes
    # Only remove connected components of pure white (>250) that are larger than 200px AND NOT inside pants/eyes?
    # Actually, let's check connected components of pure white (>250) touching nothing or large gaps
    arr[:,:,3] = alpha
    # Trim transparent bounding box
    ys, xs = np.where(alpha > 10)
    if len(ys) == 0:
        return Image.fromarray(arr)
    y0, y1 = max(0, ys.min()-2), min(h, ys.max()+3)
    x0, x1 = max(0, xs.min()-2), min(w, xs.max()+3)
    return Image.fromarray(arr[y0:y1, x0:x1])

def split_by_white_columns(img_rgb, expected_count):
    arr = np.array(img_rgb)
    # Remove tiny watermark in bottom-right 80x80 before column projection
    arr[-90:, -90:] = 255
    img_clean = Image.fromarray(arr)
    is_nonwhite = (arr[:,:,0] < 240) | (arr[:,:,1] < 240) | (arr[:,:,2] < 240)
    col_has = is_nonwhite.any(axis=0)
    # Find contiguous non-white horizontal runs
    runs = []
    in_run = False
    start = 0
    for x, val in enumerate(col_has):
        if val and not in_run:
            start = x; in_run = True
        elif not val and in_run:
            if x - start > 30:
                runs.append((start, x))
            in_run = False
    if in_run and len(col_has) - start > 30:
        runs.append((start, len(col_has)))
    print(f"  Found {len(runs)} horizontal runs (expected {expected_count}): {runs}")
    return img_clean, runs

# Slice SHOT_003 sheet (3 sprites)
s003_im = Image.open(TOOL_GEN / "watermarked_img_18101196811045596594.png").convert("RGB")
s003_clean, r3 = split_by_white_columns(s003_im, 3)
s003_names = ["kaka_slide.png", "kaka_hero.png", "aarav_run.png"]
for (x0, x1), nm in zip(r3, s003_names):
    sp = extract_sprite(s003_clean, (max(0, x0-8), 0, min(s003_clean.width, x1+8), s003_clean.height))
    sp.save(ROOT / "s003_sprites" / nm)
    print(f"  Saved s003_sprites/{nm}: {sp.size}")

# Slice SHOT_004 sheet (3 sprites)
s004_im = Image.open(TOOL_GEN / "watermarked_img_1909109053934047062.png").convert("RGB")
s004_clean, r4 = split_by_white_columns(s004_im, 3)
s004_names = ["kaka_aarav_map.png", "bunty_worried.png", "pappu_worried.png"]
for (x0, x1), nm in zip(r4, s004_names):
    sp = extract_sprite(s004_clean, (max(0, x0-8), 0, min(s004_clean.width, x1+8), s004_clean.height))
    sp.save(ROOT / "s004_sprites" / nm)
    print(f"  Saved s004_sprites/{nm}: {sp.size}")

# Slice SHOT_005A sheet (SUV + roof crew)
s005a_im = Image.open(TOOL_GEN / "watermarked_img_9464939094913227095.png").convert("RGB")
s005a_clean, r5a = split_by_white_columns(s005a_im, 2)
s005a_names = ["suv_dark_blue.png", "rohit_kaka_roof.png"]
for (x0, x1), nm in zip(r5a, s005a_names):
    sp = extract_sprite(s005a_clean, (max(0, x0-8), 0, min(s005a_clean.width, x1+8), s005a_clean.height))
    sp.save(ROOT / "s005_sprites" / nm)
    print(f"  Saved s005_sprites/{nm}: {sp.size}")

# Slice SHOT_005B sheet (Priya, Pappu, Bunty, Aarav)
s005b_im = Image.open(TOOL_GEN / "watermarked_img_9454121963654841123.png").convert("RGB")
s005b_clean, r5b = split_by_white_columns(s005b_im, 4)
s005b_names = ["priya_ask.png", "pappu_lift.png", "bunty_watch.png", "aarav_bottles.png"]
for (x0, x1), nm in zip(r5b, s005b_names):
    sp = extract_sprite(s005b_clean, (max(0, x0-8), 0, min(s005b_clean.width, x1+8), s005b_clean.height))
    sp.save(ROOT / "s005_sprites" / nm)
    print(f"  Saved s005_sprites/{nm}: {sp.size}")

# 4. Build a single 20px-grid mouth measurement contact sheet for ALL speaking characters!
def draw_grid_crop(img_path, title, crop_box):
    im = Image.open(img_path).convert("RGBA")
    # composite over light gray so transparency is visible
    bg = Image.new("RGBA", im.size, (220, 225, 230, 255))
    bg.alpha_composite(im)
    x0, y0, x1, y1 = crop_box
    x1 = min(x1, bg.width); y1 = min(y1, bg.height)
    sub = bg.crop((x0, y0, x1, y1)).convert("RGB")
    # Scale 2x for super easy visual reading
    sc = 2
    out = sub.resize((sub.width*sc, sub.height*sc), Image.Resampling.NEAREST)
    dr = ImageDraw.Draw(out)
    # Draw 20px grid in original pixel coords
    for gx in range((x0//20)*20, x1+1, 20):
        px = (gx - x0) * sc
        if 0 <= px < out.width:
            col = (255, 60, 60) if gx % 100 == 0 else (60, 140, 255)
            dr.line([(px, 0), (px, out.height)], fill=col, width=1)
            dr.text((px+2, 2), str(gx), fill=(0,0,0))
    for gy in range((y0//20)*20, y1+1, 20):
        py = (gy - y0) * sc
        if 0 <= py < out.height:
            col = (255, 60, 60) if gy % 100 == 0 else (60, 140, 255)
            dr.line([(0, py), (out.width, py)], fill=col, width=1)
            dr.text((2, py+2), str(gy), fill=(0,0,0))
    # Title banner
    dr.rectangle([(0, out.height-22), (out.width, out.height)], fill=(20,20,30))
    dr.text((6, out.height-18), title, fill=(255,255,0))
    return out

panels = [
    draw_grid_crop(ROOT/"s003_sprites/kaka_slide.png", "S003 kaka_slide", (60, 40, 280, 260)),
    draw_grid_crop(ROOT/"s003_sprites/kaka_hero.png", "S003 kaka_hero", (40, 20, 260, 240)),
    draw_grid_crop(ROOT/"s004_sprites/kaka_aarav_map.png", "S004 kaka_map", (40, 20, 260, 240)),
    draw_grid_crop(ROOT/"s004_sprites/bunty_worried.png", "S004 bunty_worried", (40, 20, 260, 240)),
    draw_grid_crop(ROOT/"s005_sprites/priya_ask.png", "S005 priya_ask", (20, 0, 240, 220)),
    draw_grid_crop(ROOT/"s005_sprites/pappu_lift.png", "S005 pappu_lift", (140, 0, 360, 220)),
    draw_grid_crop(BG_DIR/"SUV_INTERIOR_S006.png", "S006 kaka (1280x720)", (260, 160, 480, 380)),
    draw_grid_crop(BG_DIR/"SUV_INTERIOR_S006.png", "S006 aarav (1280x720)", (640, 200, 860, 420)),
]
pw, ph = 440, 440
sheet = Image.new("RGB", (pw*4, ph*2), (30,30,35))
for idx, p in enumerate(panels):
    p_fit = p.resize((pw, ph), Image.Resampling.LANCZOS)
    sheet.paste(p_fit, ((idx%4)*pw, (idx//4)*ph))
sheet.save(BUILD_DIR / "all_mouth_grids.png")
print("Saved build/ep01_s003_s006/all_mouth_grids.png")
