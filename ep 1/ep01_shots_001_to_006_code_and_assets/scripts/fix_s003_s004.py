import math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import render_ep01_s003_to_s006 as r

W, H, FPS, DUR = r.W, r.H, r.FPS, r.DUR
SR = r.SR
ROOT = r.ROOT
OUT_DIR = r.OUT_DIR

def composite_grounded(canvas, sp, cx, bottom_y, scale_x=1.0, scale_y=1.0, flip_x=False,
                       shadow_rx=68, shadow_ry=12, shadow_alpha=95):
    s = sp
    if flip_x:
        s = s.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    nw = max(1, int(s.width * scale_x))
    nh = max(1, int(s.height * scale_y))
    if nw != s.width or nh != s.height:
        s = s.resize((nw, nh), Image.Resampling.LANCZOS)
    # Draw soft elliptical ground contact shadow strictly anchored at bottom_y
    if shadow_rx > 0 and shadow_alpha > 0:
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sdr = ImageDraw.Draw(sh)
        sdr.ellipse([cx - shadow_rx, bottom_y - shadow_ry, cx + shadow_rx, bottom_y + shadow_ry],
                    fill=(28, 22, 18, shadow_alpha))
        canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(radius=6)))
    px = int(cx - s.width / 2)
    py = int(bottom_y - s.height)
    canvas.alpha_composite(s, (px, py))

def render_shot_003_v2():
    bg = Image.open(ROOT / "bgs/CITY_HOME_DOOR.png").convert("RGBA").resize((W, H), Image.Resampling.LANCZOS)
    priya = Image.open(ROOT / "s003_sprites/priya_clean.png").convert("RGBA")
    rohit = Image.open(ROOT / "s002_sprites/rohit_amused.png").convert("RGBA")
    aarav_cheer = Image.open(ROOT / "s001_sprites/aarav_cheer.png").convert("RGBA")
    aarav_run = r.load_sprite("s003_sprites/aarav_run.png", clean_holes=True)
    kaka_slide = r.load_sprite("s003_sprites/kaka_slide.png", clean_holes=True)
    kaka_hero = r.load_sprite("s003_sprites/kaka_hero.png", clean_holes=True)
    kaka_cues = r.load_cues("ep01_s003_kaka")
    kaka_start = 0.85

    def make_frame(i, t):
        canvas = bg.copy()

        # Priya standing flat on the hallway floor on far left (razor-sharp, NO clipboard!)
        p_squash = 1.0 + 0.006 * math.sin(t * 2.5)
        composite_grounded(canvas, priya, cx=155, bottom_y=705,
                           scale_x=0.80, scale_y=0.80 * p_squash, shadow_rx=58, shadow_ry=10, shadow_alpha=90)

        # Rohit standing firmly grounded on far right
        r_squash = 1.0 + 0.005 * math.sin(t * 2.2 + 1.0)
        composite_grounded(canvas, rohit, cx=1120, bottom_y=706,
                           scale_x=0.88, scale_y=0.88 * r_squash, shadow_rx=68, shadow_ry=11, shadow_alpha=95)

        # Kaka enters cleanly on the hallway floor in front of the open doorway (clear of shoe rack!)
        # Feet stay strictly planted on bottom_y=706 using grounded knee-bounce squash-and-stretch!
        vis = r.viseme_at(kaka_cues, t - kaka_start)
        if t < 5.4:
            u = min(1.0, t / 1.5)
            ease = 1 - (1 - u) ** 3
            kx = 435 + 100 * ease + math.sin(t * 7.0) * 9.0
            # Grounded knee-bend bounce (feet stay glued to y=706, knees/shoulders groove!)
            groove = 0.965 + 0.035 * abs(math.cos(t * 7.0))
            sp = r.apply_rhubarb_mouth(kaka_slide, 193, 180, 18, 11, vis)
            composite_grounded(canvas, sp, cx=kx, bottom_y=706,
                               scale_x=0.84 * (2.0 - groove), scale_y=0.84 * groove,
                               shadow_rx=95, shadow_ry=13, shadow_alpha=105)
        else:
            dt = t - 5.4
            pop_y = 1.0 - 0.03 * math.exp(-dt * 5.0) * math.cos(dt * 16.0) + 0.012 * math.sin(t * 4.5)
            sp = r.apply_rhubarb_mouth(kaka_hero, 152, 149, 17, 11, vis)
            composite_grounded(canvas, sp, cx=535, bottom_y=706,
                               scale_x=0.85, scale_y=0.85 * pop_y,
                               shadow_rx=95, shadow_ry=13, shadow_alpha=105)

        # Aarav cheers grounded on the doorway mat, then runs across the floor toward Kaka with grounded steps!
        if t < 6.2:
            a_groove = 0.96 + 0.04 * abs(math.cos(t * 5.5)) if t > 1.2 else 1.0
            composite_grounded(canvas, aarav_cheer, cx=885, bottom_y=700,
                               scale_x=1.28, scale_y=1.28 * a_groove,
                               shadow_rx=52, shadow_ry=9, shadow_alpha=90)
        else:
            u = min(1.0, (t - 6.2) / 2.2)
            ease = 1 - (1 - u) ** 2
            ax = 885 - 145 * ease
            # Grounded footstep stride (max 3px lift, shadow stays firmly on floor y=700!)
            step_lift = abs(math.sin((t - 6.2) * 10.0)) * 3.0 * (1.0 - 0.8 * u)
            a_squash = 0.97 + 0.03 * abs(math.cos((t - 6.2) * 10.0))
            composite_grounded(canvas, aarav_run, cx=ax, bottom_y=700 - step_lift,
                               scale_x=0.73, scale_y=0.73 * a_squash,
                               shadow_rx=54, shadow_ry=9, shadow_alpha=95)

        zoom = 1.0 + 0.05 * (t / DUR)
        return r.apply_camera(canvas.convert("RGB"), zoom=zoom, pan_x=-8*(t/DUR), pan_y=-4*(t/DUR))

    mix = np.zeros(int(SR * DUR), dtype=np.float32)
    r.add_audio(mix, r.synth_morning_birds(DUR), 0.0, 0.55)
    r.add_audio(mix, r.synth_whoosh(0.5, 220, 950), 0.15, 0.9)
    for bt in [0.25, 0.55, 0.80, 5.40, 5.65]:
        r.add_audio(mix, r.synth_dholak_hit(), bt, 0.55)
    r.add_audio(mix, r.synth_cheer_chord(0.7), 5.42, 0.9)
    r.add_audio(mix, r.load_wav_48k("ep01_s003_kaka"), kaka_start, 1.05)
    for ft in [6.3, 6.6, 6.9, 7.2, 7.5, 7.8]:
        r.add_audio(mix, r.synth_thud(0.10, 145), ft, 0.35)

    return r.encode_shot("SHOT_003", OUT_DIR / "ep01_SHOT_003_kaka_entrance_10s.mp4",
                         OUT_DIR / "ep01_SHOT_003_qa.png", make_frame, mix)

def render_shot_004_v2():
    bg = Image.open(ROOT / "bgs/CITY_HOME_LIVING.png").convert("RGBA").resize((W, H), Image.Resampling.LANCZOS)
    bg_soft = bg.filter(ImageFilter.GaussianBlur(radius=1.0))
    # Ultra-clean high-res sprites (zero dirty holes, zero blurry upscaling!)
    priya = Image.open(ROOT / "s003_sprites/priya_clean.png").convert("RGBA")
    kaka_table = Image.open(ROOT / "s004_sprites/kaka_aarav_table_clean.png").convert("RGBA")
    bunty = Image.open(ROOT / "s004_sprites/bunty_worried.png").convert("RGBA")
    pappu = Image.open(ROOT / "s004_sprites/pappu_worried.png").convert("RGBA")

    bunty_cues = r.load_cues("ep01_s004_bunty")
    kaka_cues = r.load_cues("ep01_s004_kaka")
    bunty_start = 0.55
    kaka_start = 4.10

    def make_frame(i, t):
        canvas = bg_soft.copy()

        # Priya standing warmly on far left (razor-sharp high-res, waist/hips cleanly extending below frame!)
        r.composite_sprite(canvas, priya, cx=115, bottom_y=895 + math.sin(t*2.0)*2.0, scale=0.96)

        # Worried Bunty & Pappu standing in mid-ground behind the wooden table on the right
        b_vis = r.viseme_at(bunty_cues, t - bunty_start)
        b_sp = r.apply_rhubarb_mouth(bunty, 180, 155, 18, 10, b_vis)
        tremble_b = math.sin(t * 24.0) * 1.8 if (0.5 <= t <= 4.2 or t >= 6.5) else 0.0
        r.composite_sprite(canvas, b_sp, cx=975 + tremble_b, bottom_y=645 + math.sin(t*3.2)*2.5, scale=0.90)

        tremble_p = math.sin(t * 26.0 + 1.1) * 2.0 if t >= 2.0 else 0.0
        r.composite_sprite(canvas, pappu, cx=1185 + tremble_p, bottom_y=700 + math.sin(t*3.5+0.5)*2.5, scale=0.90)

        # Foreground spotless Kaka & Aarav fist-bumping behind the full solid wooden table & Kaaligarh map!
        # Extend solid wood table across bottom-right cleanly if needed so Bunty/Pappu sit naturally behind table!
        k_vis = r.viseme_at(kaka_cues, t - kaka_start)
        k_sp = r.apply_rhubarb_mouth(kaka_table, 350, 178, 22, 11, k_vis)
        bump = math.exp(-((t - 4.35)/0.18)**2) * (-6.0)
        # Place kaka_table cleanly spanning cx=640, bottom_y=722 (table spans bottom cleanly!)
        r.composite_sprite(canvas, k_sp, cx=505, bottom_y=724 + math.sin(t*2.5)*1.5 + bump, scale=0.94)

        # Subtle highlight pulse on the red-circled Kaaligarh well icon on the map during 7.0-10.0s
        # Well icon in kaka_aarav_table_clean.png (852x652) is around x=285, y=545 -> composite ~(470, 616)
        if t >= 7.0:
            overlay = Image.new("RGBA", (W, H), (0,0,0,0))
            odr = ImageDraw.Draw(overlay)
            pulse = 0.5 + 0.5 * math.sin((t - 7.0) * 8.0)
            rad = int(20 + 9 * pulse)
            wx, wy = 382, 622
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
    s3 = render_shot_003_v2()
    s4 = render_shot_004_v2()
    combo = Image.new("RGB", (1920, 540), (10, 10, 14))
    combo.paste(s3.resize((960, 540), Image.Resampling.LANCZOS), (0, 0))
    combo.paste(s4.resize((960, 540), Image.Resampling.LANCZOS), (960, 0))
    combo.save("build/ep01_s003_s006/s003_s004_v2_qa.png")
    print("[FIXED] Saved build/ep01_s003_s006/s003_s004_v2_qa.png")
