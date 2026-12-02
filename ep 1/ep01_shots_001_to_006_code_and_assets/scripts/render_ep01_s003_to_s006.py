import os, json, math, subprocess
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy.ndimage import label as cc_label
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path("assets/ep01_kaale_kuan")
OUT_DIR = Path("/working_dir/c_d43f0df80bf06fa4/artifacts/file_generation/ttl=63d/output")
BUILD_DIR = Path("build/ep01_s003_s006")
OUT_DIR.mkdir(parents=True, exist_ok=True)
BUILD_DIR.mkdir(parents=True, exist_ok=True)

W, H, FPS, DUR = 1280, 720, 30, 10.0
N_FRAMES = int(FPS * DUR)
SR = 48000

# ---------------- Utility: Clean trapped pure-white background holes ----------------
def clean_trapped_white(im_rgba, thresh=252, min_area=180):
    arr = np.array(im_rgba)
    r, g, b, a = arr[:,:,0], arr[:,:,1], arr[:,:,2], arr[:,:,3]
    pure_w = (a > 200) & (r >= thresh) & (g >= thresh) & (b >= thresh)
    labeled, n = cc_label(pure_w)
    if n > 0:
        counts = np.bincount(labeled.ravel())
        for idx in range(1, n+1):
            if counts[idx] >= min_area:
                arr[labeled == idx, 3] = 0
    return Image.fromarray(arr)

def load_sprite(rel_path, clean_holes=True):
    im = Image.open(ROOT / rel_path).convert("RGBA")
    if clean_holes:
        im = clean_trapped_white(im)
    return im

# ---------------- Utility: 4x-Supersampled Rhubarb Lip-Sync ----------------
def load_cues(name):
    p = ROOT / "rhubarb" / f"{name}.json"
    return json.loads(p.read_text())["mouthCues"]

def viseme_at(cues, t_local):
    if t_local < 0:
        return None
    for c in cues:
        if c["start"] <= t_local <= c["end"]:
            return c["value"]
    return None

def sample_skin_rgb(im_rgba, cx, cy, rx, ry):
    arr = np.array(im_rgba)
    h, w, _ = arr.shape
    pts = [
        (cx - int(rx*1.35), cy + int(ry*0.3)),
        (cx + int(rx*1.35), cy + int(ry*0.3)),
        (cx, cy + int(ry*1.45)),
    ]
    cols = []
    for px, py in pts:
        if 2 <= px < w-2 and 2 <= py < h-2:
            patch = arr[py-2:py+3, px-2:px+3]
            valid = patch[patch[:,:,3] > 200]
            if len(valid) > 0:
                med = np.median(valid[:,:3], axis=0)
                if med.mean() > 80:
                    cols.append(med)
    if not cols:
        return (218, 162, 122)
    c = np.median(cols, axis=0)
    return (int(c[0]), int(c[1]), int(c[2]))

def apply_rhubarb_mouth(im_rgba, cx, cy, rx, ry, viseme, skin_rgb=None, lip_color=(165, 72, 68)):
    if viseme is None:
        return im_rgba
    out = im_rgba.copy()
    if skin_rgb is None:
        skin_rgb = sample_skin_rgb(out, cx, cy, rx, ry)
    # 4x supersampled patch
    pad = int(max(rx, ry) * 2.2) + 8
    x0, y0 = max(0, cx - pad), max(0, cy - pad)
    x1, y1 = min(out.width, cx + pad), min(out.height, cy + pad)
    pw, ph = x1 - x0, y1 - y0
    sc = 4
    lcx, lcy = (cx - x0) * sc, (cy - y0) * sc
    lrx, lry = rx * sc, ry * sc

    patch = Image.new("RGBA", (pw*sc, ph*sc), (0,0,0,0))
    dr = ImageDraw.Draw(patch)
    # Soft skin cover over printed mouth (keeps mustache above intact by limiting top to lcy - lry*0.95)
    dr.ellipse([lcx - lrx*1.12, lcy - lry*0.92, lcx + lrx*1.12, lcy + lry*1.12],
               fill=(skin_rgb[0], skin_rgb[1], skin_rgb[2], 255))

    ink = (32, 22, 18, 255)
    dark_in = (78, 24, 28, 255)
    tongue = (212, 102, 102, 255)
    teeth = (248, 246, 242, 255)
    lw = max(3, int(sc * 1.1))

    if viseme in ("X", "A"):
        # Closed relaxed smile line
        dr.arc([lcx - lrx*0.8, lcy - lry*0.55, lcx + lrx*0.8, lcy + lry*0.45],
               start=15, end=165, fill=ink, width=lw+1)
    elif viseme == "B":
        # Slightly parted / clenched teeth
        dr.rounded_rectangle([lcx - lrx*0.82, lcy - lry*0.42, lcx + lrx*0.82, lcy + lry*0.42],
                             radius=int(lry*0.35), fill=teeth, outline=ink, width=lw)
    elif viseme == "C":
        # Medium open vowel
        dr.ellipse([lcx - lrx*0.82, lcy - lry*0.62, lcx + lrx*0.82, lcy + lry*0.72],
                   fill=dark_in, outline=ink, width=lw)
        dr.pieslice([lcx - lrx*0.74, lcy - lry*0.56, lcx + lrx*0.74, lcy + lry*0.18],
                    start=190, end=350, fill=teeth)
        dr.ellipse([lcx - lrx*0.48, lcy + lry*0.12, lcx + lrx*0.48, lcy + lry*0.65], fill=tongue)
    elif viseme == "D":
        # Wide open 'Ah'
        dr.ellipse([lcx - lrx*0.92, lcy - lry*0.72, lcx + lrx*0.92, lcy + lry*0.95],
                   fill=dark_in, outline=ink, width=lw)
        dr.rectangle([lcx - lrx*0.68, lcy - lry*0.66, lcx + lrx*0.68, lcy - lry*0.28], fill=teeth)
        dr.ellipse([lcx - lrx*0.55, lcy + lry*0.20, lcx + lrx*0.55, lcy + lry*0.88], fill=tongue)
        dr.ellipse([lcx - lrx*0.92, lcy - lry*0.72, lcx + lrx*0.92, lcy + lry*0.95],
                   outline=ink, width=lw)
    elif viseme == "E":
        # Rounded mid-open 'Oh/Eh'
        dr.ellipse([lcx - lrx*0.68, lcy - lry*0.58, lcx + lrx*0.68, lcy + lry*0.72],
                   fill=dark_in, outline=ink, width=lw)
        dr.ellipse([lcx - lrx*0.42, lcy + lry*0.18, lcx + lrx*0.42, lcy + lry*0.66], fill=tongue)
    elif viseme == "F":
        # Small rounded 'Oo'
        dr.ellipse([lcx - lrx*0.44, lcy - lry*0.48, lcx + lrx*0.44, lcy + lry*0.55],
                   fill=dark_in, outline=ink, width=lw)
    elif viseme == "G":
        # Upper teeth on lower lip 'Fv'
        dr.rounded_rectangle([lcx - lrx*0.76, lcy - lry*0.42, lcx + lrx*0.76, lcy + lry*0.35],
                             radius=int(lry*0.25), fill=teeth, outline=ink, width=lw)
        dr.line([lcx - lrx*0.72, lcy + lry*0.15, lcx + lrx*0.72, lcy + lry*0.15], fill=lip_color+(255,), width=lw+1)
    elif viseme == "H":
        # Wide grin / 'L'
        dr.ellipse([lcx - lrx*0.86, lcy - lry*0.55, lcx + lrx*0.86, lcy + lry*0.65],
                   fill=dark_in, outline=ink, width=lw)
        dr.rectangle([lcx - lrx*0.65, lcy - lry*0.50, lcx + lrx*0.65, lcy - lry*0.15], fill=teeth)
        dr.ellipse([lcx - lrx*0.45, lcy + lry*0.02, lcx + lrx*0.45, lcy + lry*0.58], fill=tongue)
        dr.ellipse([lcx - lrx*0.86, lcy - lry*0.55, lcx + lrx*0.86, lcy + lry*0.65],
                   outline=ink, width=lw)

    patch_small = patch.resize((pw, ph), Image.Resampling.LANCZOS)
    # Alpha-clip patch strictly to original sprite's opaque pixels
    orig_alpha = np.array(out.crop((x0, y0, x1, y1)))[:,:,3]
    p_arr = np.array(patch_small)
    p_arr[:,:,3] = np.minimum(p_arr[:,:,3], orig_alpha)
    out.alpha_composite(Image.fromarray(p_arr), (x0, y0))
    return out

def composite_sprite(canvas, sp, cx, bottom_y, scale=1.0, flip_x=False, rot_deg=0.0):
    s = sp
    if flip_x:
        s = s.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    if abs(scale - 1.0) > 1e-3:
        nw = max(1, int(s.width * scale))
        nh = max(1, int(s.height * scale))
        s = s.resize((nw, nh), Image.Resampling.LANCZOS)
    if abs(rot_deg) > 0.05:
        s = s.rotate(rot_deg, resample=Image.Resampling.BICUBIC, expand=True)
    px = int(cx - s.width / 2)
    py = int(bottom_y - s.height)
    canvas.alpha_composite(s, (px, py))

def apply_camera(frame_rgb, zoom=1.0, pan_x=0.0, pan_y=0.0):
    if abs(zoom - 1.0) < 1e-4 and abs(pan_x) < 0.5 and abs(pan_y) < 0.5:
        return frame_rgb
    cw = W / zoom
    ch = H / zoom
    x0 = (W - cw) / 2.0 + pan_x
    y0 = (H - ch) / 2.0 + pan_y
    x0 = max(0.0, min(W - cw, x0))
    y0 = max(0.0, min(H - ch, y0))
    return frame_rgb.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.Resampling.LANCZOS)

# ---------------- Utility: Audio Synthesis & Mastering ----------------
def load_wav_48k(name):
    p = ROOT / "audio" / f"{name}.wav"
    tmp = BUILD_DIR / f"{name}_48k.wav"
    subprocess.run(["ffmpeg", "-y", "-i", str(p), "-ar", str(SR), "-ac", "1", "-c:a", "pcm_s16le", str(tmp)],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    _, data = wavfile.read(tmp)
    return data.astype(np.float32) / 32768.0

def add_audio(mix, sig, start_s, gain=1.0):
    i0 = int(start_s * SR)
    if i0 >= len(mix): return
    n = min(len(sig), len(mix) - i0)
    if n > 0:
        mix[i0:i0+n] += sig[:n] * gain

def synth_whoosh(dur=0.45, f0=250, f1=900):
    t = np.linspace(0, dur, int(SR*dur), endpoint=False)
    rng = np.random.default_rng(42)
    noise = rng.normal(0, 1, len(t))
    env = np.sin(np.pi * t / dur) ** 1.5
    # simple moving avg smoothing
    k = np.ones(18) / 18.0
    sig = np.convolve(noise, k, mode="same") * env * 0.25
    tone = np.sin(2*np.pi*(f0 + (f1-f0)*(t/dur))*t) * env * 0.08
    return (sig + tone).astype(np.float32)

def synth_dholak_hit(dur=0.22, f_start=150, f_end=68):
    t = np.linspace(0, dur, int(SR*dur), endpoint=False)
    freq = f_start * ((f_end / f_start) ** (t / dur))
    phase = 2 * np.pi * np.cumsum(freq) / SR
    env = np.exp(-t * 16.0)
    return (np.sin(phase) * env * 0.45).astype(np.float32)

def synth_cheer_chord(dur=0.6):
    t = np.linspace(0, dur, int(SR*dur), endpoint=False)
    env = np.exp(-t * 4.5) * np.minimum(1.0, t * 40.0)
    sig = (np.sin(2*np.pi*392*t) + 0.8*np.sin(2*np.pi*493.88*t) + 0.7*np.sin(2*np.pi*587.33*t)) / 2.5
    return (sig * env * 0.16).astype(np.float32)

def synth_paper_rustle(dur=0.5):
    t = np.linspace(0, dur, int(SR*dur), endpoint=False)
    rng = np.random.default_rng(7)
    n = rng.normal(0, 1, len(t))
    hp = n - np.convolve(n, np.ones(12)/12.0, mode="same")
    env = np.sin(np.pi * t / dur) * (0.6 + 0.4*np.sin(2*np.pi*14*t))
    return (hp * env * 0.12).astype(np.float32)

def synth_thud(dur=0.18, f=110):
    t = np.linspace(0, dur, int(SR*dur), endpoint=False)
    return (np.sin(2*np.pi*f*t * np.exp(-t*5)) * np.exp(-t*22) * 0.4).astype(np.float32)

def synth_morning_birds(dur=10.0):
    t = np.linspace(0, dur, int(SR*dur), endpoint=False)
    sig = np.zeros_like(t)
    for bt in [0.4, 1.9, 3.1, 5.4, 7.2, 8.8]:
        i0 = int(bt * SR)
        cd = int(0.16 * SR)
        if i0 + cd < len(sig):
            ct = np.linspace(0, 0.16, cd, endpoint=False)
            f = 2600 + 800 * np.sin(2*np.pi*12*ct)
            sig[i0:i0+cd] += np.sin(2*np.pi*np.cumsum(f)/SR) * np.sin(np.pi*ct/0.16) * 0.035
    return sig.astype(np.float32)

def synth_suv_engine(dur=10.0):
    t = np.linspace(0, dur, int(SR*dur), endpoint=False)
    rng = np.random.default_rng(99)
    sig = np.zeros_like(t)
    # 0.35-1.15s starter crank
    m1 = (t >= 0.35) & (t < 1.15)
    t1 = t[m1] - 0.35
    crank = np.sin(2*np.pi*18*t1) * (0.5 + 0.5*np.sin(2*np.pi*6.5*t1))
    sig[m1] += (np.sin(2*np.pi*95*t1) * (0.4 + 0.6*np.maximum(0, crank)) * 0.22)
    # 1.15-10.0s diesel SUV roar -> smooth highway cruise
    m2 = t >= 1.15
    t2 = t[m2] - 1.15
    rpm_f = np.where(t2 < 1.3, 62 + 48*(t2/1.3), 82 + 22*np.minimum(1.0, (t2-1.3)/5.0))
    phase = 2*np.pi*np.cumsum(rpm_f)/SR
    eng = (0.55*np.sin(phase) + 0.30*np.sin(2*phase) + 0.15*np.sin(3*phase))
    # low-pass filtered road/wind noise
    noise = np.convolve(rng.normal(0, 1, len(t2)), np.ones(45)/45.0, mode="same")
    env = np.minimum(1.0, t2 / 0.25) * 0.16
    sig[m2] += (eng * env + noise * env * 0.45)
    return sig.astype(np.float32)

def encode_shot(shot_id, out_mp4, qa_png, frame_gen_fn, mix_audio):
    raw_wav = BUILD_DIR / f"{shot_id}_raw.wav"
    mast_wav = BUILD_DIR / f"{shot_id}_master.wav"
    mix_clip = np.clip(mix_audio, -0.98, 0.98)
    wavfile.write(raw_wav, SR, (mix_clip * 32767).astype(np.int16))
    subprocess.run([
        "ffmpeg", "-y", "-i", str(raw_wav),
        "-af", "highpass=f=45,loudnorm=I=-16:TP=-1.5:LRA=8",
        "-ar", str(SR), "-ac", "2", str(mast_wav)
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo", "-vcodec", "rawvideo", "-s", f"{W}x{H}", "-pix_fmt", "rgb24", "-r", str(FPS), "-i", "-",
        "-i", str(mast_wav),
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
        str(out_mp4)
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    qa_indices = [15, 65, 115, 165, 225, 275]
    qa_frames = []
    for i in range(N_FRAMES):
        t = i / FPS
        fr = frame_gen_fn(i, t)
        if fr.mode != "RGB":
            fr = fr.convert("RGB")
        proc.stdin.write(fr.tobytes())
        if i in qa_indices:
            qa_frames.append((t, fr.copy()))
    proc.stdin.close()
    proc.wait()
    if proc.returncode != 0:
        raise RuntimeError(f"FFmpeg failed on {shot_id}")

    # Save 3x2 QA sheet
    tw, th = 426, 240
    sheet = Image.new("RGB", (tw*3, th*2), (18, 18, 22))
    dr = ImageDraw.Draw(sheet)
    for idx, (ts, qf) in enumerate(qa_frames):
        thumb = qf.resize((tw, th), Image.Resampling.LANCZOS)
        ox, oy = (idx % 3)*tw, (idx // 3)*th
        sheet.paste(thumb, (ox, oy))
        dr.rectangle([ox+4, oy+4, ox+128, oy+24], fill=(15, 15, 20))
        dr.text((ox+8, oy+8), f"{shot_id} t={ts:.2f}s", fill=(255, 235, 90))
    sheet.save(qa_png)
    print(f"[DONE] {out_mp4.name} & {qa_png.name}")
    return sheet

# ==============================================================================
# SHOT 003: Kaka's Govinda-style entrance (00:00:20 - 00:00:30)
# ==============================================================================
def render_shot_003():
    bg = Image.open(ROOT / "bgs/CITY_HOME_DOOR.png").convert("RGBA").resize((W, H), Image.Resampling.LANCZOS)
    priya = load_sprite("s001_sprites/priya_smile.png", clean_holes=False)
    rohit = load_sprite("s002_sprites/rohit_amused.png", clean_holes=False)
    aarav_cheer = load_sprite("s001_sprites/aarav_cheer.png", clean_holes=False)
    aarav_run = load_sprite("s003_sprites/aarav_run.png", clean_holes=True)
    kaka_slide = load_sprite("s003_sprites/kaka_slide.png", clean_holes=True)
    kaka_hero = load_sprite("s003_sprites/kaka_hero.png", clean_holes=True)
    kaka_cues = load_cues("ep01_s003_kaka")
    kaka_start = 0.85

    def make_frame(i, t):
        canvas = bg.copy()
        # Subtle warm sunlit glow from open doorway (left-center)
        # Priya standing warmly on far left
        priya_bob = math.sin(t * 2.5) * 2.0
        composite_sprite(canvas, priya, cx=155, bottom_y=698 + priya_bob, scale=1.48)

        # Rohit standing amused on far right
        rohit_bob = math.sin(t * 2.2 + 1.0) * 2.0
        composite_sprite(canvas, rohit, cx=1120, bottom_y=700 + rohit_bob, scale=0.90)

        # Kaka enters from sunlit doorway with Govinda slide (0.0-5.4s), then strikes heroic pose (5.4-10.0s)
        vis = viseme_at(kaka_cues, t - kaka_start)
        if t < 5.4:
            # Slide from doorway (cx=360 -> 510) with bouncy Govinda shoulder shimmy
            u = min(1.0, t / 1.4)
            ease = 1 - (1 - u) ** 3
            kx = 340 + 175 * ease + math.sin(t * 7.5) * 8.0
            ky = 695 + abs(math.sin(t * 7.5)) * (-12.0)
            rot = math.sin(t * 7.5) * 3.2
            sp = apply_rhubarb_mouth(kaka_slide, 193, 180, 18, 11, vis)
            composite_sprite(canvas, sp, cx=kx, bottom_y=ky, scale=0.84, rot_deg=rot)
        else:
            # Heroic dance pose lowering sunglasses & pointing!
            dt = t - 5.4
            pop = 1.0 + 0.04 * math.exp(-dt * 6.0) * math.sin(dt * 18.0)
            ky = 695 + math.sin(t * 4.5) * 4.0
            sp = apply_rhubarb_mouth(kaka_hero, 152, 149, 17, 11, vis)
            composite_sprite(canvas, sp, cx=525, bottom_y=ky, scale=0.86 * pop, rot_deg=math.sin(t*4.5)*1.5)

        # Aarav cheers excitedly (0.0-6.2s), then runs joyfully toward Kaka (6.2-10.0s)
        if t < 6.2:
            jump = abs(math.sin(t * 6.0)) * (-18.0) if t > 1.2 else math.sin(t*3.0)*(-3.0)
            composite_sprite(canvas, aarav_cheer, cx=880, bottom_y=692 + jump, scale=1.32)
        else:
            u = min(1.0, (t - 6.2) / 2.2)
            ease = 1 - (1 - u) ** 2
            ax = 890 - 175 * ease
            ay = 692 + abs(math.sin((t - 6.2) * 11.0)) * (-22.0) * (1.0 - 0.5*u)
            composite_sprite(canvas, aarav_run, cx=ax, bottom_y=ay, scale=0.72, flip_x=False, rot_deg=math.sin(t*11)*3.0)

        # Low-angle hero push-in
        zoom = 1.0 + 0.055 * (t / DUR)
        return apply_camera(canvas.convert("RGB"), zoom=zoom, pan_x=-10*(t/DUR), pan_y=-6*(t/DUR))

    mix = np.zeros(int(SR * DUR), dtype=np.float32)
    add_audio(mix, synth_morning_birds(DUR), 0.0, 0.55)
    add_audio(mix, synth_whoosh(0.5, 220, 950), 0.15, 0.9)
    # Retro Bollywood dholak entrance beat!
    for bt in [0.25, 0.55, 0.80, 5.40, 5.65]:
        add_audio(mix, synth_dholak_hit(), bt, 0.55)
    add_audio(mix, synth_cheer_chord(0.7), 5.42, 0.9)
    add_audio(mix, load_wav_48k("ep01_s003_kaka"), kaka_start, 1.05)
    # Aarav footsteps running toward Kaka
    for ft in [6.3, 6.6, 6.9, 7.2, 7.5, 7.8]:
        add_audio(mix, synth_thud(0.10, 145), ft, 0.35)

    return encode_shot("SHOT_003", OUT_DIR / "ep01_SHOT_003_kaka_entrance_10s.mp4",
                       OUT_DIR / "ep01_SHOT_003_qa.png", make_frame, mix)

# ==============================================================================
# SHOT 004: Kaka's fearless catchphrase (00:00:30 - 00:00:40)
# ==============================================================================
def render_shot_004():
    bg = Image.open(ROOT / "bgs/CITY_HOME_LIVING.png").convert("RGBA").resize((W, H), Image.Resampling.LANCZOS)
    # Slight warm soft focus on living room background for medium two-shot depth
    bg_soft = bg.filter(ImageFilter.GaussianBlur(radius=1.2))
    priya = load_sprite("s001_sprites/priya_smile.png", clean_holes=False)
    kaka_map = load_sprite("s004_sprites/kaka_aarav_map.png", clean_holes=True)
    bunty = load_sprite("s004_sprites/bunty_worried.png", clean_holes=True)
    pappu = load_sprite("s004_sprites/pappu_worried.png", clean_holes=True)

    bunty_cues = load_cues("ep01_s004_bunty")
    kaka_cues = load_cues("ep01_s004_kaka")
    bunty_start = 0.55
    kaka_start = 4.10

    def make_frame(i, t):
        canvas = bg_soft.copy()
        # Priya warmly watching from far left edge
        composite_sprite(canvas, priya, cx=105, bottom_y=860 + math.sin(t*2.0)*2, scale=1.78)

        # Worried Bunty & Pappu behind on the right half
        b_vis = viseme_at(bunty_cues, t - bunty_start)
        b_sp = apply_rhubarb_mouth(bunty, 180, 155, 18, 10, b_vis)
        tremble_b = math.sin(t * 24.0) * 1.8 if (0.5 <= t <= 4.2 or t >= 6.5) else 0.0
        composite_sprite(canvas, b_sp, cx=875 + tremble_b, bottom_y=690 + math.sin(t*3.2)*3, scale=1.08)

        tremble_p = math.sin(t * 26.0 + 1.1) * 2.2 if t >= 2.0 else 0.0
        composite_sprite(canvas, pappu, cx=1145 + tremble_p, bottom_y=715 + math.sin(t*3.5+0.5)*3, scale=1.02)

        # Foreground Kaka & Aarav fist-bumping over the unfolded mountain map!
        k_vis = viseme_at(kaka_cues, t - kaka_start)
        k_sp = apply_rhubarb_mouth(kaka_map, 192, 154, 20, 10, k_vis)
        # Subtle energetic fist-bump bounce at t=4.2s
        bump = math.exp(-((t - 4.35)/0.18)**2) * (-8.0)
        composite_sprite(canvas, k_sp, cx=485, bottom_y=720 + math.sin(t*3.0)*3.0 + bump, scale=1.18)

        # Highlight pulse on the red-circled Kaaligarh well icon on the map during 7.2-10.0s
        if t >= 7.0:
            overlay = Image.new("RGBA", (W, H), (0,0,0,0))
            odr = ImageDraw.Draw(overlay)
            pulse = 0.5 + 0.5 * math.sin((t - 7.0) * 8.0)
            rad = int(20 + 10 * pulse)
            # Map well icon position in composite coords (~cx=518, y=646)
            wx, wy = 518, 646
            odr.ellipse([wx-rad, wy-rad, wx+rad, wy+rad], outline=(235, 55, 45, int(190*(1-0.3*pulse))), width=4)
            canvas.alpha_composite(overlay)

        zoom = 1.02 + 0.055 * (t / DUR)
        return apply_camera(canvas.convert("RGB"), zoom=zoom, pan_x=-15*(t/DUR), pan_y=5*(t/DUR))

    mix = np.zeros(int(SR * DUR), dtype=np.float32)
    add_audio(mix, synth_paper_rustle(0.55), 0.15, 0.9)
    add_audio(mix, load_wav_48k("ep01_s004_bunty"), bunty_start, 1.05)
    add_audio(mix, load_wav_48k("ep01_s004_kaka"), kaka_start, 1.05)
    add_audio(mix, synth_thud(0.14, 125), 4.32, 0.55)
    add_audio(mix, synth_cheer_chord(0.55), 7.20, 0.65)

    return encode_shot("SHOT_004", OUT_DIR / "ep01_SHOT_004_kaka_catchphrase_10s.mp4",
                       OUT_DIR / "ep01_SHOT_004_qa.png", make_frame, mix)

# ==============================================================================
# SHOT 005: Loading the mountain SUV (00:00:40 - 00:00:50)
# ==============================================================================
def render_shot_005():
    bg = Image.open(ROOT / "bgs/CITY_STREET_OUTSIDE.png").convert("RGBA").resize((W, H), Image.Resampling.LANCZOS)
    suv = load_sprite("s005_sprites/suv_dark_blue.png", clean_holes=True)
    roof_crew = load_sprite("s005_sprites/rohit_kaka_roof.png", clean_holes=True)
    priya = load_sprite("s005_sprites/priya_ask.png", clean_holes=True)
    pappu = load_sprite("s005_sprites/pappu_lift.png", clean_holes=True)
    bunty = load_sprite("s005_sprites/bunty_watch.png", clean_holes=True)
    aarav = load_sprite("s005_sprites/aarav_bottles.png", clean_holes=True)

    priya_cues = load_cues("ep01_s005_priya")
    pappu_cues = load_cues("ep01_s005_pappu")
    priya_start = 0.80
    pappu_start = 3.30

    def make_frame(i, t):
        canvas = bg.copy()
        # Soft ground contact shadow under SUV & cast
        sh = Image.new("RGBA", (W, H), (0,0,0,0))
        sdr = ImageDraw.Draw(sh)
        sdr.ellipse([75, 615, 625, 680], fill=(25, 22, 18, 85))
        sdr.ellipse([640, 650, 1235, 700], fill=(25, 22, 18, 60))
        canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(radius=8)))

        # Rohit & Kaka on the SUV roof tying luggage straps (behind roof rack front edge -> draw slightly above SUV roof!)
        tug = math.sin(t * 4.2) * 3.5
        composite_sprite(canvas, roof_crew, cx=315 + tug, bottom_y=368 + abs(math.sin(t*4.2))*(-3), scale=0.44)

        # Rugged dark-blue mountain SUV parked in left-center driveway
        # Slight suspension dip as luggage is cinched
        dip = math.sin(t * 4.2) * 1.5
        composite_sprite(canvas, suv, cx=355, bottom_y=665 + dip, scale=0.78)

        # Priya gesturing warmly asking about water bottles
        p_vis = viseme_at(priya_cues, t - priya_start)
        p_sp = apply_rhubarb_mouth(priya, 134, 114, 15, 10, p_vis)
        composite_sprite(canvas, p_sp, cx=685, bottom_y=685 + math.sin(t*2.4)*2.0, scale=0.56)

        # Pappu straining comically to lift Bunty's oversized brown suitcase
        pp_vis = viseme_at(pappu_cues, t - pappu_start)
        pp_sp = apply_rhubarb_mouth(pappu, 263, 129, 22, 11, pp_vis)
        strain_x = math.sin(t * 22.0) * 2.5 if (2.5 <= t <= 8.5) else math.sin(t * 10.0) * 1.0
        strain_y = math.sin(t * 5.0) * (-4.0)
        composite_sprite(canvas, pp_sp, cx=870 + strain_x, bottom_y=692 + strain_y, scale=0.56)

        # Bunty watching nervously beside Pappu
        composite_sprite(canvas, bunty, cx=1050, bottom_y=688 + math.sin(t*3.0)*2.0, scale=0.55)

        # Aarav walking eagerly from far right carrying two water bottles toward Priya/SUV
        u = min(1.0, max(0.0, (t - 0.5) / 7.5))
        ax = 1215 - 110 * u
        ay = 695 + abs(math.sin(t * 7.5)) * (-8.0) * (1.0 - 0.6*u)
        composite_sprite(canvas, aarav, cx=ax, bottom_y=ay, scale=0.54)

        zoom = 1.0 + 0.04 * (t / DUR)
        return apply_camera(canvas.convert("RGB"), zoom=zoom, pan_x=12*(t/DUR), pan_y=-4*(t/DUR))

    mix = np.zeros(int(SR * DUR), dtype=np.float32)
    add_audio(mix, synth_morning_birds(DUR), 0.0, 0.7)
    add_audio(mix, synth_thud(0.16, 105), 0.45, 0.55)
    add_audio(mix, load_wav_48k("ep01_s005_priya"), priya_start, 1.05)
    add_audio(mix, synth_thud(0.20, 88), 3.05, 0.6)
    add_audio(mix, load_wav_48k("ep01_s005_pappu"), pappu_start, 1.05)
    add_audio(mix, synth_thud(0.16, 115), 8.60, 0.5)

    return encode_shot("SHOT_005", OUT_DIR / "ep01_SHOT_005_loading_suv_10s.mp4",
                       OUT_DIR / "ep01_SHOT_005_qa.png", make_frame, mix)

# ==============================================================================
# SHOT 006: Engine roars to life (00:00:50 - 00:01:00)
# ==============================================================================
def render_shot_006():
    base = Image.open(ROOT / "bgs/SUV_INTERIOR_S006.png").convert("RGBA").resize((W, H), Image.Resampling.LANCZOS)
    kaka_cues = load_cues("ep01_s006_kaka")
    aarav_cues = load_cues("ep01_s006_aarav")
    kaka_start = 2.15
    aarav_start = 6.15

    # Pre-build a soft window-only mask for subtle morning highway speed streaks outside left/right windows
    arr_b = np.array(base)
    # Left window region (x<215, y=70..410) & Right window region (x>1110, y=50..420) bright sky/greenery
    win_mask = np.zeros((H, W), dtype=bool)
    win_mask[60:410, 0:215] = True
    win_mask[50:425, 1110:W] = True
    # Only where pixels are bright outdoor sky/foliage (exclude dark window frame and Kaka's red gamcha/hand)
    r, g, b = arr_b[:,:,0], arr_b[:,:,1], arr_b[:,:,2]
    is_outdoor = (g > 140) & (r < 235) & ((g.astype(int) - r.astype(int)) > -35)
    is_sky = (b > 195) & (g > 195)
    win_mask = win_mask & (is_outdoor | is_sky)

    def make_frame(i, t):
        fr = base.copy()
        # 4x Rhubarb lip-sync on Kaka (376, 318) and Aarav (758, 333)
        k_vis = viseme_at(kaka_cues, t - kaka_start)
        a_vis = viseme_at(aarav_cues, t - aarav_start)
        if k_vis is not None:
            fr = apply_rhubarb_mouth(fr, 376, 318, 24, 14, k_vis)
        if a_vis is not None:
            fr = apply_rhubarb_mouth(fr, 758, 333, 19, 11, a_vis)

        # Subtle passing highway light/motion streaks through side windows once SUV accelerates (t > 1.8s)
        if t > 1.6:
            speed = min(1.0, (t - 1.6) / 3.0)
            ov = Image.new("RGBA", (W, H), (0,0,0,0))
            odr = ImageDraw.Draw(ov)
            for k_idx in range(6):
                sy = int(95 + k_idx * 48)
                sx_l = int((k_idx * 90 - t * (320 + 260*speed)) % 260) - 40
                sx_r = int((k_idx * 110 + t * (320 + 260*speed)) % 240) + 1090
                alpha = int(42 * speed)
                odr.line([(sx_l, sy), (sx_l + 65, sy + 12)], fill=(255, 252, 220, alpha), width=5)
                odr.line([(sx_r, sy), (sx_r + 65, sy - 12)], fill=(255, 252, 220, alpha), width=5)
            ov_arr = np.array(ov)
            ov_arr[~win_mask, 3] = 0
            fr.alpha_composite(Image.fromarray(ov_arr))

        # Engine ignition rumble (0.5-1.9s) + smooth highway road suspension bounce (1.9-10.0s)
        if 0.45 <= t < 1.9:
            rumble_env = math.sin(math.pi * (t - 0.45) / 1.45)
            dx = math.sin(t * 58.0) * 3.5 * rumble_env
            dy = math.cos(t * 72.0) * 4.5 * rumble_env
        elif t >= 1.9:
            dx = math.sin(t * 3.2) * 2.5
            dy = math.sin(t * 9.5) * 2.2 + math.sin(t * 21.0) * 0.9
        else:
            dx, dy = 0.0, 0.0

        zoom = 1.02 + 0.045 * (t / DUR)
        return apply_camera(fr.convert("RGB"), zoom=zoom, pan_x=dx, pan_y=dy)

    mix = np.zeros(int(SR * DUR), dtype=np.float32)
    add_audio(mix, synth_suv_engine(DUR), 0.0, 1.0)
    add_audio(mix, load_wav_48k("ep01_s006_kaka"), kaka_start, 1.08)
    add_audio(mix, load_wav_48k("ep01_s006_aarav"), aarav_start, 1.08)
    add_audio(mix, synth_cheer_chord(0.6), 8.20, 0.55)

    return encode_shot("SHOT_006", OUT_DIR / "ep01_SHOT_006_engine_roars_10s.mp4",
                       OUT_DIR / "ep01_SHOT_006_qa.png", make_frame, mix)

if __name__ == "__main__":
    s3 = render_shot_003()
    s4 = render_shot_004()
    s5 = render_shot_005()
    s6 = render_shot_006()
    # Combine all 4 QA sheets into a single 2x2 overview for single-turn visual inspection
    w, h = 960, 540
    combo = Image.new("RGB", (w*2, h*2), (10, 10, 14))
    for idx, sh in enumerate([s3, s4, s5, s6]):
        combo.paste(sh.resize((w, h), Image.Resampling.LANCZOS), ((idx%2)*w, (idx//2)*h))
    combo.save(BUILD_DIR / "all_4_shots_qa_check.png")
    print("[ALL DONE] Saved build/ep01_s003_s006/all_4_shots_qa_check.png")
