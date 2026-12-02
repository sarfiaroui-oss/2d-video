#!/usr/bin/env python3
"""
Kalighat Gaon — Complete 1-Minute Studio Horror Renderer (Standalone & Reusable)
Reproduces kalighat_studio_60s_final.mp4 (1280x720, 30 FPS, H.264 + AAC) using 100% CPU.

Usage:
    python3 src/render_studio_60s.py --output output/kalighat_studio_60s.mp4
    python3 src/render_studio_60s.py --smoke-test   # fast 1-second verification of all 8 scenes
"""
import argparse, json, math, os, subprocess, sys
import numpy as np
from scipy.io import wavfile
from scipy import signal
from PIL import Image, ImageDraw, ImageFilter, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")
sys.path.insert(0, os.path.join(ROOT, "src"))

from studio_engine import (
    W, H, make_wheel_disc, make_mirror_tile, scroll_bg, render_bg_ken_burns,
    night_grade, add_fg_mist, get_viseme, render_dialogue_character, render_shrine_door_entry
)

def build_master_soundtrack(out_wav):
    """Synthesize procedural horror SFX bed and mix with locked Hindi voices (loudnorm mastered)."""
    SR, DUR = 44100, 60.0
    N = int(SR * DUR)
    t_arr = np.linspace(0, DUR, N, endpoint=False)
    rng = np.random.default_rng(2026)
    mix = np.zeros(N, dtype=np.float64)

    # Storm rain bed
    b_r, a_r = signal.butter(2, [300/(SR/2), 3400/(SR/2)], btype="band")
    rain = signal.lfilter(b_r, a_r, rng.standard_normal(N)) * 0.045
    renv = np.ones(N); renv[:int(8*SR)] = 1.35; renv[int(42*SR):] = 1.45
    mix += rain * renv

    # Eerie horror drone
    drone = (
        0.050 * np.sin(2 * np.pi * 73.4 * t_arr) +
        0.032 * np.sin(2 * np.pi * 77.8 * t_arr + 0.4 * np.sin(2 * np.pi * 0.18 * t_arr)) +
        0.022 * np.sin(2 * np.pi * 110.0 * t_arr)
    ) * (0.55 + 0.45 * np.sin(2 * np.pi * 0.12 * t_arr))
    denv = np.ones(N) * 0.7; denv[int(34*SR):int(59*SR)] = 1.45
    mix += drone * denv

    # Royal Enfield single-cylinder thump (0.0 -> 7.6s, decelerating & stalling)
    bn = int(7.6 * SR); tb = t_arr[:bn]
    spd = np.where(tb < 5.6, 1.0, np.maximum(0.0, 1.0 - (tb - 5.6) / 1.9))
    ph = np.cumsum(2 * np.pi * (7.0 + 17.0 * spd) / SR)
    thump = 0.16*np.sin(ph) + 0.12*np.sin(2*ph) + 0.07*np.sin(3*ph) + 0.04*np.sin(5*ph)
    sput = np.where(tb > 6.3, (0.5 + 0.5*np.sin(2*np.pi*6.0*tb)) * np.maximum(0.0, (7.5 - tb)/1.2), 1.0)
    be, ae = signal.butter(2, 420/(SR/2), btype="low")
    mix[:bn] += signal.lfilter(be, ae, thump) * sput * (0.35 + 0.65 * spd)

    def add_boom(ts, dur=1.6, amp=0.45, cut=180.0):
        i0 = int(ts * SR); n = min(int(dur * SR), N - i0)
        if n <= 0: return
        tn = np.linspace(0, n / SR, n, endpoint=False)
        b, a = signal.butter(2, cut / (SR / 2), btype="low")
        mix[i0:i0+n] += signal.lfilter(b, a, rng.standard_normal(n)) * np.exp(-tn*(3.2/dur)) * np.minimum(1.0, tn/0.025) * amp

    def add_step(ts, amp=0.14, splash=False):
        i0 = int(ts * SR); n = min(int(0.14 * SR), N - i0)
        if n <= 0: return
        tn = np.linspace(0, n / SR, n, endpoint=False)
        lo, hi = (260, 2400) if splash else (110, 900)
        b, a = signal.butter(2, [lo/(SR/2), hi/(SR/2)], btype="band")
        mix[i0:i0+n] += signal.lfilter(b, a, rng.standard_normal(n)) * np.exp(-tn * 28.0) * amp

    def add_sting(ts, dur=2.0, amp=0.20):
        i0 = int(ts * SR); n = min(int(dur * SR), N - i0)
        if n <= 0: return
        tn = np.linspace(0, n / SR, n, endpoint=False)
        st = np.sin(2*np.pi*370*tn) + 0.9*np.sin(2*np.pi*392*tn) + 0.7*np.sin(2*np.pi*523.3*tn)
        mix[i0:i0+n] += st * np.minimum(1.0, tn/0.04) * np.exp(-tn * 1.9) * amp

    def add_bubble(ts, amp=0.15):
        i0 = int(ts * SR); n = min(int(0.16 * SR), N - i0)
        if n <= 0: return
        tn = np.linspace(0, n / SR, n, endpoint=False)
        ph_b = np.cumsum(2 * np.pi * (130.0 + 280.0 * (tn / 0.16) ** 1.5) / SR)
        mix[i0:i0+n] += np.sin(ph_b) * np.sin(np.pi * tn / 0.16) * amp

    for ts in np.arange(8.2, 14.8, 0.52): add_step(ts, 0.12, False)
    for ts in np.arange(21.2, 27.8, 0.48): add_step(ts, 0.14, True)
    add_boom(33.2, 0.55, 0.55, 240.0)
    add_sting(34.0, 2.0, 0.20)
    for ts in np.arange(42.0, 50.0, 0.45):
        add_boom(ts, 0.14, 0.28, 110.0); add_boom(ts + 0.14, 0.12, 0.20, 110.0)
    for ts in np.arange(42.1, 49.9, 0.23): add_step(ts, 0.16, True)
    add_boom(44.2, 1.8, 0.60, 220.0); add_boom(47.4, 1.8, 0.60, 220.0)
    for ts in np.arange(50.2, 59.6, 0.36): add_bubble(ts + float(rng.uniform(-0.08, 0.08)), 0.15)
    for ts in np.arange(50.4, 58.2, 0.52): add_step(ts, 0.17, True)
    add_boom(57.4, 2.0, 0.62, 220.0)

    fn = int(0.8 * SR); mix[-fn:] *= np.linspace(1.0, 0.0, fn)
    sfx_p = out_wav + ".sfx.wav"
    wavfile.write(sfx_p, SR, (np.clip(mix, -0.95, 0.95) * 32767).astype(np.int16))
    subprocess.run([
        "ffmpeg", "-y", "-i", sfx_p,
        "-i", os.path.join(ASSETS, "audio", "kg3_04_maya.wav"),
        "-i", os.path.join(ASSETS, "audio", "kg3_08_witch.wav"),
        "-i", os.path.join(ASSETS, "audio", "kg3_09_vikram.wav"),
        "-filter_complex",
        "[0:a]volume=1.0[bed];"
        "[1:a]atrim=0:5.9,adelay=15100|15100,volume=1.35[m];"
        "[2:a]atrim=0:7.6,adelay=34200|34200,volume=1.35[w];"
        "[3:a]atrim=0:4.4,adelay=51200|51200,volume=1.45[v1];"
        "[3:a]atrim=0.6:3.0,adelay=55600|55600,lowpass=f=1700,volume=1.15[v2];"
        "[bed][m][w][v1][v2]amix=inputs=5:duration=first:normalize=0,"
        "highpass=f=45,loudnorm=I=-16:TP=-1.5:LRA=8[out]",
        "-map", "[out]", "-ar", "44100", "-ac", "2", out_wav
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    os.remove(sfx_p)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", default=os.path.join(ROOT, "output", "kalighat_studio_60s.mp4"))
    ap.add_argument("--smoke-test", action="store_true")
    args = ap.parse_args()
    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)

    with open(os.path.join(ASSETS, "char_rig_meta.json")) as f:
        rig_meta = json.load(f)
    rhubarb = {}
    for k in ("kg3_04_maya", "kg3_08_witch", "kg3_09_vikram"):
        with open(os.path.join(ASSETS, "rhubarb", f"{k}.json")) as f:
            rhubarb[k] = json.load(f).get("mouthCues", [])

    chars = {k: Image.open(os.path.join(ASSETS, "chars", f"{k}.png")).convert("RGBA")
             for k in ("maya_human", "maya_back", "vikram_back", "kalighat_dayan", "maya_demon", "vikram")}

    cyc_dir = os.path.join(ASSETS, "studio_cycles")
    bike_im = Image.open(os.path.join(cyc_dir, "bike_side_kalighat.png")).convert("RGBA")
    bw, bh = bike_im.size
    rear_c, front_c, w_rad = (int(bw*0.245), int(bh*0.808)), (int(bw*0.855), int(bh*0.808)), int(bh*0.145)
    front_wheel = make_wheel_disc(bike_im, front_c, w_rad)
    rear_wheel = make_wheel_disc(bike_im, rear_c, w_rad)

    def load_cyc(prefix, count, find_lan=False):
        out = []
        for i in range(count):
            im = Image.open(os.path.join(cyc_dir, f"{prefix}_{i}.png")).convert("RGBA")
            na = np.array(im)[:, :, 3] > 128
            th, nw = im.height, im.width
            hy, hx = np.where(na[:int(th*0.22), :])
            hcx = float(np.median(hx)) if len(hx) else nw / 2.0
            lan = None
            if find_lan:
                ly, lx = np.where(na[int(th*0.25):int(th*0.65), :])
                lm = lx > (hcx + nw * 0.18)
                lan = (float(np.median(lx[lm])), float(np.median(ly[lm])) + int(th*0.25)) if lm.sum() > 20 else (nw*0.85, th*0.42)
            out.append((im, hcx, lan))
        return out

    maya_walk = load_cyc("maya_walk", 5, find_lan=True)
    vikram_walk = load_cyc("vikram_walk", 6)
    vikram_run = load_cyc("vikram_run", 6)
    dayan_chase = [(im, hcx) for (im, hcx, _) in load_cyc("dayan_chase", 6)]
    sink_poses = [night_grade(Image.open(os.path.join(cyc_dir, f"vikram_sink_{i}.png")).convert("RGBA"), 0.90, 0.94, 1.05) for i in range(6)]
    sink_p2_flip = ImageOps.mirror(sink_poses[1])

    tile_road = make_mirror_tile(os.path.join(ASSETS, "bgs", "village_dirt_road_night.png"))
    tile_swamp = make_mirror_tile(os.path.join(ASSETS, "bgs", "swamp_pond_night.png"))
    bg_trees = Image.open(os.path.join(ASSETS, "bgs", "night_trees_dialogue.png")).convert("RGB")
    bg_shrine = Image.open(os.path.join(ASSETS, "bgs", "kalighat_ruin_shrine.png")).convert("RGB")
    bg_bones = Image.open(os.path.join(ASSETS, "bgs", "hut_interior_bones.png")).convert("RGB")
    bg_qs = Image.open(os.path.join(ASSETS, "bgs", "black_swamp_close.png")).convert("RGB")

    rng = np.random.default_rng(101)
    rain_x, rain_y = rng.uniform(0, W, 125), rng.uniform(0, H, 125)
    FPS = 30
    state = {"bike_scroll": 0.0, "bike_angle": 0.0}

    def render_at(t):
        dt = 1.0 / FPS
        if t < 8.0:
            spd = 1.0 if t < 5.6 else max(0.0, 1.0 - (t - 5.6) / 1.9)
            state["bike_scroll"] += 540.0 * spd * dt
            state["bike_angle"] = (state["bike_angle"] - 820.0 * spd * dt) % 360.0
            canvas = scroll_bg(tile_road, state["bike_scroll"]).convert("RGBA")
            bf = bike_im.copy()
            bf.alpha_composite(front_wheel.rotate(state["bike_angle"], resample=Image.Resampling.BICUBIC), (front_c[0]-w_rad, front_c[1]-w_rad))
            bf.alpha_composite(rear_wheel.rotate(state["bike_angle"], resample=Image.Resampling.BICUBIC), (rear_c[0]-w_rad, rear_c[1]-w_rad))
            b_h = 465; b_w = int(round(bw * (b_h / bh)))
            b_res = night_grade(bf.resize((b_w, b_h), Image.Resampling.LANCZOS), 0.88, 0.93, 1.04)
            bump = (math.sin(t*22.0)*2.4 + math.sin(t*7.5)*4.2) * (0.25 + 0.75*spd)
            bx = int(260 + (1.0 - spd)*140 + math.sin(t*1.4)*16*spd); by = int(235 + bump)
            sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(sh).ellipse([bx+45, by+b_h-22, bx+b_w-30, by+b_h+14], fill=(0, 0, 0, 155))
            canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(radius=10)))
            hl_x, hl_y = bx + int(b_w*0.72), by + int(b_h*0.45)
            flick = (0.92 + 0.08*math.sin(t*31.0)) if t < 6.2 else (0.22 + 0.78*max(0.0, math.sin(t*48.0)))
            cone = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            cd = ImageDraw.Draw(cone, "RGBA")
            cd.polygon([(hl_x, hl_y-16), (W+120, hl_y-110), (W+120, hl_y+185), (hl_x, hl_y+24)], fill=(255, 224, 130, int(85*flick)))
            cd.ellipse([hl_x-36, hl_y-36, hl_x+36, hl_y+36], fill=(255, 238, 165, int(175*flick)))
            canvas.alpha_composite(cone.filter(ImageFilter.GaussianBlur(radius=18)))
            canvas.alpha_composite(b_res, (bx, by))
            add_fg_mist(canvas, t, speed=260.0*spd + 40.0, alpha_max=40)
            rd = ImageDraw.Draw(canvas, "RGBA")
            rvx = 280.0 + 660.0*spd
            for k in range(115):
                rx, ry = (rain_x[k] - t*rvx)%W, (rain_y[k] + t*620.0)%H
                rd.line([(rx, ry), (rx - int(8+15*spd), ry+26)], fill=(185, 212, 238, 125), width=2)
        elif t < 15.0:
            lt = t - 8.0
            canvas = scroll_bg(tile_road, 120.0 + lt*88.0).convert("RGBA")
            im, hcx, (lx, ly) = maya_walk[int((lt*7.5) % len(maya_walk))]
            bob = abs(math.sin(lt*7.5*math.pi/2.5))*4.0
            mx, gy = int(280 + (lt/7.0)*620), 688
            px, py = int(mx - hcx), int(gy - im.height - bob)
            sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(sh).ellipse([mx-65, gy-14, mx+65, gy+12], fill=(0, 0, 0, 140))
            canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(radius=7)))
            canvas.alpha_composite(night_grade(im), (px, py))
            gx, gyl = px + lx, py + ly
            gl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            fl = 0.90 + 0.10*math.sin(t*19.0)
            ImageDraw.Draw(gl, "RGBA").ellipse([gx-78, gyl-78, gx+78, gyl+78], fill=(255, 185, 65, int(92*fl)))
            ImageDraw.Draw(gl, "RGBA").ellipse([gx-32, gyl-32, gx+32, gyl+32], fill=(255, 228, 125, int(155*fl)))
            canvas.alpha_composite(gl.filter(ImageFilter.GaussianBlur(radius=16)))
            add_fg_mist(canvas, t, 110.0, 45)
        elif t < 21.0:
            lt = t - 15.0
            canvas = render_bg_ken_burns(bg_trees, lt/6.0, 1.10, 1.18).convert("RGBA")
            vis = get_viseme(rhubarb["kg3_04_maya"], max(0.0, lt - 0.1))
            sp_m = render_dialogue_character(chars["maya_human"], rig_meta["maya_human"], t, viseme=vis, scale_h=1420)
            canvas.alpha_composite(sp_m, (int(640 - sp_m.width/2), int(1440 - sp_m.height)))
        elif t < 28.0:
            lt = t - 21.0
            canvas = scroll_bg(tile_swamp, lt*95.0).convert("RGBA")
            gy = 690
            vi, vcx, _ = vikram_walk[int((lt*8.2)%len(vikram_walk))]
            mi, mcx, (lx, ly) = maya_walk[int((lt*7.6)%len(maya_walk))]
            vx = int(210 + (lt/7.0)*520); mx = vx + 250
            canvas.alpha_composite(night_grade(vi, 0.90, 0.94, 1.05), (int(vx-vcx), int(gy-vi.height-abs(math.sin(lt*8.2*math.pi/3.0))*4.5)))
            mpx, mpy = int(mx-mcx), int(gy-mi.height-abs(math.sin(lt*7.6*math.pi/2.5))*4.0)
            canvas.alpha_composite(night_grade(mi), (mpx, mpy))
            gx, gyl = mpx+lx, mpy+ly
            gl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(gl, "RGBA").ellipse([gx-84, gyl-84, gx+84, gyl+84], fill=(255, 185, 65, 92))
            canvas.alpha_composite(gl.filter(ImageFilter.GaussianBlur(radius=16)))
            add_fg_mist(canvas, t, 130.0, 52)
        elif t < 34.0:
            lt = t - 28.0
            canvas = render_shrine_door_entry(bg_shrine, chars["maya_back"], (lt/3.0)*0.72, t) if lt < 3.0 else render_shrine_door_entry(bg_shrine, chars["vikram_back"], (lt-3.0)/3.0, t)
        elif t < 42.0:
            lt = t - 34.0
            canvas = render_bg_ken_burns(bg_bones, lt/8.0, 1.04, 1.18).convert("RGBA")
            sx, sy = (int(math.sin(t*28.0)*4), int(math.cos(t*23.0)*3)) if lt > 0.4 else (0, 0)
            vis = get_viseme(rhubarb["kg3_08_witch"], max(0.0, lt - 0.2))
            sd = render_dialogue_character(chars["kalighat_dayan"], rig_meta["kalighat_dayan"], t, viseme=vis, scale_h=980, night_tint=0.99)
            sm = render_dialogue_character(chars["maya_demon"], rig_meta["maya_demon"], t, viseme="C" if (lt%1.4<0.35) else "X", scale_h=880, night_tint=0.97)
            canvas.alpha_composite(sd, (int(480 - sd.width/2 + sx), int(980 - sd.height + sy)))
            canvas.alpha_composite(sm, (int(930 - sm.width/2 - sx), int(940 - sm.height + sy)))
            canvas.alpha_composite(Image.new("RGBA", (W, H), (140, 12, 16, int(28 + 22*abs(math.sin(t*4.5))))))
        elif t < 50.0:
            lt = t - 42.0
            canvas = scroll_bg(tile_road, 600.0 + lt*430.0).convert("RGBA")
            gy = 692
            ri, rcx, _ = vikram_run[int((lt*13.0)%len(vikram_run))]
            di, dcx = dayan_chase[int((lt*10.5)%len(dayan_chase))]
            vx = int(680 + math.sin(lt*1.4)*55 + (lt/8.0)*200)
            dx = int(vx - 375 + (lt/8.0)*110)
            canvas.alpha_composite(night_grade(di, 0.94, 0.92, 1.02), (int(dx-dcx), int(gy-di.height-22.0-math.sin(lt*7.5)*14.0)))
            canvas.alpha_composite(night_grade(ri, 0.90, 0.94, 1.06), (int(vx-rcx), int(gy-ri.height-abs(math.sin(lt*13.0*math.pi/3.0))*12.0)))
            add_fg_mist(canvas, t, 360.0, 48)
            if abs(t-44.2)<0.08 or abs(t-47.4)<0.07 or abs(t-49.2)<0.06:
                canvas.alpha_composite(Image.new("RGBA", (W, H), (215, 232, 255, 115)))
        else:
            lt = t - 50.0; u = lt / 10.0
            zoom = 1.03 + 0.14 * u
            cw, ch = int(bg_qs.width/zoom), int(bg_qs.height/zoom)
            sh_a = 4.5 if lt < 8.5 else 1.5
            x0c = max(0, min(bg_qs.width-cw, (bg_qs.width-cw)//2 + int(math.sin(lt*24.0)*sh_a)))
            y0c = max(0, min(bg_qs.height-ch, (bg_qs.height-ch)//2 + int(math.cos(lt*19.0)*sh_a*0.7)))
            canvas = bg_qs.crop((x0c, y0c, x0c+cw, y0c+ch)).resize((W, H), Image.Resampling.LANCZOS).convert("RGBA")
            mud_y = 548
            if lt < 1.8:
                pim, sx, td, es, si = sink_poses[0], math.sin(lt*14)*14, math.sin(lt*11)*4.5, (lt/1.8)*32, 1.0
            elif lt < 4.8:
                st = lt - 1.8; ci = int(st*2.4)%4
                pim = sink_poses[1] if ci==0 else (sink_poses[2] if ci in (1,3) else sink_p2_flip)
                sx, td, es, si = math.sin(lt*16)*18, math.sin(lt*13)*6.0, 14+(st/3.0)*45, 1.35
            elif lt < 6.8:
                st = lt - 4.8
                pim, sx, td, es, si = sink_poses[3], math.sin(lt*18)*10, math.sin(lt*15)*4.5, 12+(st/2.0)*58, 1.1
            elif lt < 8.3:
                st = lt - 6.8
                pim, sx, td, es, si = sink_poses[4], math.sin(lt*20)*7, math.sin(lt*14)*3.5, 16+(st/1.5)*82, 0.85
            elif lt < 9.55:
                st = lt - 8.3
                pim, sx, td, es, si = sink_poses[5], math.sin(lt*22)*4.5, math.sin(lt*16)*5.0, 20+(st/1.25)*(sink_poses[5].height+15), 0.65
            else:
                pim, sx, td, es, si = None, 0.0, 0.0, 0.0, 0.4
            cx_n = int(640 + sx)
            if pim is not None:
                rim = pim.rotate(td, resample=Image.Resampling.BICUBIC, expand=True)
                lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                lay.alpha_composite(rim, (int(cx_n - rim.width/2), int(mud_y + es - rim.height + 18)))
                la = np.array(lay); la[mud_y:, :, 3] = 0
                canvas.alpha_composite(Image.fromarray(la, "RGBA"))
            fgm = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            md = ImageDraw.Draw(fgm, "RGBA")
            cw_m = int(175 - 45*u)
            md.ellipse([cx_n-cw_m, mud_y-16, cx_n+cw_m, mud_y+28], fill=(16, 18, 22, 240), outline=(65, 74, 82, 185), width=3)
            for k in range(7):
                bx = cx_n - cw_m + 25 + int(k*(cw_m*1.7/6.0) + math.sin(lt*6.5+k*1.7)*14)
                br = int(5 + math.sin(((lt*2.2+k*0.29)%1.0)*math.pi)*14)
                md.ellipse([bx-br, mud_y-br//2, bx+br, mud_y+br], fill=(22, 26, 30, 235), outline=(92, 102, 112, 185), width=2)
            canvas.alpha_composite(fgm)
            if abs(lt - 7.4) < 0.08:
                canvas.alpha_composite(Image.new("RGBA", (W, H), (215, 232, 255, 125)))
            if lt > 9.35:
                canvas.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(255*min(1.0, (lt-9.35)/0.65)))))
        return canvas.convert("RGB")

    if args.smoke_test:
        for ts in (2.5, 11.0, 17.5, 24.5, 31.0, 37.5, 45.5, 55.8):
            im = render_at(ts)
            assert im.size == (W, H)
        print("SMOKE TEST PASSED: All 8 studio scenes rendered cleanly!")
        return

    master_wav = os.path.join(ASSETS, "audio", "master_60s.wav")
    if not os.path.exists(master_wav):
        build_master_soundtrack(master_wav)

    cmd = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "pipe:0",
        "-i", master_wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "128k", "-shortest", args.output
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fidx in range(FPS * 60):
        proc.stdin.write(render_at(fidx / FPS).tobytes())
    proc.stdin.close()
    assert proc.wait() == 0
    print("Rendered complete 60s studio video ->", args.output)

if __name__ == "__main__":
    main()
