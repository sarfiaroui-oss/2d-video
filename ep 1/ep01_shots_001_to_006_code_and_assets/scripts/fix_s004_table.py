import math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import render_ep01_s003_to_s006 as r

W, H, FPS, DUR = r.W, r.H, r.FPS, r.DUR
SR = r.SR
ROOT = r.ROOT
OUT_DIR = r.OUT_DIR

def render_shot_004_v3():
    bg = Image.open(ROOT / "bgs/CITY_HOME_LIVING.png").convert("RGBA").resize((W, H), Image.Resampling.LANCZOS)
    bg_soft = bg.filter(ImageFilter.GaussianBlur(radius=1.0))
    priya = Image.open(ROOT / "s003_sprites/priya_clean.png").convert("RGBA")
    kaka_table = Image.open(ROOT / "s004_sprites/kaka_aarav_table_clean.png").convert("RGBA")
    bunty = Image.open(ROOT / "s004_sprites/bunty_worried.png").convert("RGBA")
    pappu = Image.open(ROOT / "s004_sprites/pappu_worried.png").convert("RGBA")

    # Extend kaka_table's wooden table seamlessly all the way to the right edge of the 1280px canvas!
    # First inspect exact vertical column of the table near the right end of kaka_table (around x = width - 45)
    kt_scaled = kaka_table.resize((int(kaka_table.width * 0.94), int(kaka_table.height * 0.94)), Image.Resampling.LANCZOS)
    # Build a full-width wooden table extension strip sampled cleanly from kt_scaled's right-most clean table column!
    kt_arr = np.array(kt_scaled)
    # Find where the table top ink line starts vertically in column x = kt_scaled.width - 60
    sample_x = kt_scaled.width - 10
    col_strip = kt_arr[:, sample_x:sample_x+4, :]  # (h, 4, 4)
    # Find top of table (where opaque starts below Aarav's arm -> search from bottom up or y > 380)
    table_ys = np.where(col_strip[435:, 0, 3] > 200)[0]
    table_top_local = 435 + int(table_ys[0]) if len(table_ys) > 0 else 460
    # Create clean table extension image of width 520 matching kt_scaled height
    ext_w = 520
    ext_arr = np.zeros((kt_scaled.height, ext_w, 4), dtype=np.uint8)
    # Tile that 1px clean vertical wood+ink slice across ext_w for 100% seamless perspective/color match!
    for y in range(table_top_local, kt_scaled.height):
        ext_arr[y, :, :] = col_strip[y, 0, :]
    table_ext = Image.fromarray(ext_arr)

    bunty_cues = r.load_cues("ep01_s004_bunty")
    kaka_cues = r.load_cues("ep01_s004_kaka")
    bunty_start = 0.55
    kaka_start = 4.10

    def make_frame(i, t):
        canvas = bg_soft.copy()

        # Priya standing warmly on far left
        r.composite_sprite(canvas, priya, cx=115, bottom_y=895 + math.sin(t*2.0)*2.0, scale=0.96)

        # Worried Bunty & Pappu standing behind the full-width wooden table (bottom_y well below table top!)
        b_vis = r.viseme_at(bunty_cues, t - bunty_start)
        b_sp = r.apply_rhubarb_mouth(bunty, 180, 155, 18, 10, b_vis)
        tremble_b = math.sin(t * 24.0) * 1.8 if (0.5 <= t <= 4.2 or t >= 6.5) else 0.0
        r.composite_sprite(canvas, b_sp, cx=975 + tremble_b, bottom_y=658 + math.sin(t*3.2)*2.5, scale=0.94)

        tremble_p = math.sin(t * 26.0 + 1.1) * 2.0 if t >= 2.0 else 0.0
        r.composite_sprite(canvas, pappu, cx=1185 + tremble_p, bottom_y=720 + math.sin(t*3.5+0.5)*2.5, scale=0.92)

        # Foreground Kaka & Aarav + full-width wooden table (extended seamlessly to x=1280!)
        k_vis = r.viseme_at(kaka_cues, t - kaka_start)
        k_sp = r.apply_rhubarb_mouth(kaka_table, 350, 178, 22, 11, k_vis)
        k_sp_s = k_sp.resize((kt_scaled.width, kt_scaled.height), Image.Resampling.LANCZOS)
        bump = math.exp(-((t - 4.35)/0.18)**2) * (-5.0)
        by = int(724 + math.sin(t*2.5)*1.5 + bump)
        kx0 = int(505 - kt_scaled.width / 2)
        ky0 = int(by - kt_scaled.height)

        # Paste seamless right-side table extension first (strictly aligned to kt_scaled's right edge)
        canvas.alpha_composite(table_ext, (kx0 + kt_scaled.width - 12, ky0))
        # Paste Kaka + Aarav + map table on top
        canvas.alpha_composite(k_sp_s, (kx0, ky0))

        # Exact highlight pulse centered right on the Kaaligarh well icon on the map during 7.0-10.0s
        if t >= 7.0:
            overlay = Image.new("RGBA", (W, H), (0,0,0,0))
            odr = ImageDraw.Draw(overlay)
            pulse = 0.5 + 0.5 * math.sin((t - 7.0) * 8.0)
            rad = int(19 + 8 * pulse)
            wx, wy = 414, 622
            odr.ellipse([wx-rad, wy-rad, wx+rad, wy+rad], outline=(235, 55, 45, int(195*(1-0.25*pulse))), width=4)
            canvas.alpha_composite(overlay)

        zoom = 1.02 + 0.045 * (t / DUR)
        return r.apply_camera(canvas.convert("RGB"), zoom=zoom, pan_x=-10*(t/DUR), pan_y=4*(t/DUR))

    mix = np.zeros(int(SR * DUR), dtype=np.float32)
    r.add_audio(mix, r.synth_paper_rustle(0.55), 0.15, 0.9)
    r.add_audio(mix, r.load_wav_48k("ep01_s004_bunty"), bunty_start, 1.05)
    r.add_audio(mix, r.load_wav_48k("ep01_s004_kaka"), kaka_start, 1.05)
    r.add_audio(mix, r.synth_thud(0.14, 125), 4.32, 0.55)
    r.add_audio(mix, r.synth_cheer_chord(0.55), 7.20, 0.65)

    return r.encode_shot("SHOT_004", OUT_DIR / "ep01_SHOT_004_kaka_catchphrase_10s.mp4",
                         OUT_DIR / "ep01_SHOT_004_qa.png", make_frame, mix)

if __name__ == "__main__":
    render_shot_004_v3()
