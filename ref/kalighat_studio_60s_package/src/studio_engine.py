"""
Reusable 2D Studio Horror Animation Engine (100% CPU: Python 3.11 + Pillow + NumPy + SciPy + FFmpeg)
Implements the approved Kalighat Gaon 1-minute studio workflow:
  - Clean alpha extraction & 6-frame cohesive sprite-sheet slicing
  - Side-profile vehicle wheel separation & spinning wheel compositing
  - Seamless mirror-tiled horizontal parallax background scrolling
  - 4x-supersampled Rhubarb lip-sync (alpha-clipped local cheek skin sampling) + natural eyelid blinking
  - Full lower-jaw + fangs drop for demonic characters
  - Stone shrine forward door-entry compositing
  - Foreground parallax depth mist & storm rain
  - Procedural horror SFX synthesizer (rain, drone, bike engine, footsteps, door slam, sting, heartbeat, thunder, mud bubbles)
"""
import math, os, json
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage, signal

W, H = 1280, 720

def clean_rgba_sheet(im_path, kill_inner_white=True):
    """Remove solid pure white (#FFFFFF) background cleanly with zero white fringe halos."""
    im = Image.open(im_path).convert("RGBA")
    arr = np.array(im, dtype=np.uint8)
    rgb = arr[:, :, :3].astype(np.int16)
    is_w = (rgb[:, :, 0] > 236) & (rgb[:, :, 1] > 236) & (rgb[:, :, 2] > 236)
    lab, _ = ndimage.label(is_w)
    border = set(lab[0, :]) | set(lab[-1, :]) | set(lab[:, 0]) | set(lab[:, -1])
    border.discard(0)
    bg = np.isin(lab, list(border))
    if kill_inner_white:
        inner_w = is_w & (~bg)
        ilab, nlab = ndimage.label(inner_w)
        for i in range(1, nlab + 1):
            comp = (ilab == i)
            if comp.sum() >= 18:
                bg |= comp
    fg = ~ndimage.binary_dilation(bg, iterations=1)
    arr[:, :, 3] = fg.astype(np.uint8) * 255
    return Image.fromarray(arr, "RGBA")

def slice_6frame_sheet(im_path, out_dir, prefix, target_h=370, keep_indices=None):
    """Slice a 3x2 (6-frame) sprite sheet into height-normalized transparent PNGs."""
    os.makedirs(out_dir, exist_ok=True)
    sheet = clean_rgba_sheet(im_path, kill_inner_white=True)
    arr = np.array(sheet)
    fg = arr[:, :, 3] > 128
    lab, n = ndimage.label(ndimage.binary_dilation(fg, iterations=5))
    figs = []
    for i in range(1, n + 1):
        ys, xs = np.where((lab == i) & fg)
        if len(ys) < 1800:
            continue
        y0, y1, x0, x1 = int(ys.min()), int(ys.max()) + 1, int(xs.min()), int(xs.max()) + 1
        figs.append(((y0 + y1) / 2.0, (x0 + x1) / 2.0, x0, y0, x1, y1))
    assert len(figs) == 6, f"Expected 6 figures in {im_path}, found {len(figs)}"
    figs_y = sorted(figs, key=lambda c: c[0])
    all6 = sorted(figs_y[:3], key=lambda c: c[1]) + sorted(figs_y[3:], key=lambda c: c[1])
    indices = keep_indices if keep_indices is not None else [0, 1, 2, 3, 4, 5]
    saved = []
    for out_i, idx in enumerate(indices):
        _, _, x0, y0, x1, y1 = all6[idx]
        crop = sheet.crop((max(0, x0 - 4), max(0, y0 - 4), min(arr.shape[1], x1 + 4), min(arr.shape[0], y1 + 4)))
        nw = max(1, int(round(crop.width * (target_h / crop.height))))
        norm = crop.resize((nw, target_h), Image.Resampling.LANCZOS)
        p = os.path.join(out_dir, f"{prefix}_{out_i}.png")
        norm.save(p)
        saved.append(p)
    return saved

def make_wheel_disc(im, center, rad):
    """Extract a clean circular wheel disc for real rotation."""
    cx, cy = center
    crop = im.crop((cx - rad, cy - rad, cx + rad, cy + rad)).copy()
    m = Image.new("L", (2 * rad, 2 * rad), 0)
    ImageDraw.Draw(m).ellipse([2, 2, 2 * rad - 2, 2 * rad - 2], fill=255)
    crop.putalpha(Image.fromarray(np.minimum(np.array(crop.getchannel("A")), np.array(m)), "L"))
    return crop

def make_mirror_tile(bg_path, w=W, h=H):
    """Build a seamless 2x-wide mirror-tiled canvas for infinite horizontal parallax scrolling."""
    im = Image.open(bg_path).convert("RGB").resize((w, h), Image.Resampling.LANCZOS)
    fl = im.transpose(Image.FLIP_LEFT_RIGHT)
    t = Image.new("RGB", (w * 2, h))
    t.paste(im, (0, 0))
    t.paste(fl, (w, 0))
    return t

def scroll_bg(tile, offset_px, w=W, h=H):
    ox = int(offset_px) % (w * 2)
    if ox + w <= w * 2:
        return tile.crop((ox, 0, ox + w, h))
    p1 = tile.crop((ox, 0, w * 2, h))
    p2 = tile.crop((0, 0, w - p1.width, h))
    out = Image.new("RGB", (w, h))
    out.paste(p1, (0, 0))
    out.paste(p2, (p1.width, 0))
    return out

def render_bg_ken_burns(bg_rgb, u, zoom0=1.0, zoom1=1.12):
    z = zoom0 + (zoom1 - zoom0) * max(0.0, min(1.0, u))
    cw, ch = int(bg_rgb.width / z), int(bg_rgb.height / z)
    x0 = (bg_rgb.width - cw) // 2
    y0 = (bg_rgb.height - ch) // 2
    return bg_rgb.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.Resampling.LANCZOS)

def night_grade(im_rgba, r=0.89, g=0.94, b=1.05):
    arr = np.array(im_rgba, dtype=np.float32)
    arr[:, :, 0] *= r
    arr[:, :, 1] *= g
    arr[:, :, 2] *= b
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA")

def add_fg_mist(canvas, t, speed=140.0, alpha_max=48):
    m = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    md = ImageDraw.Draw(m, "RGBA")
    for k in range(5):
        mx = int(((k * 340 - t * speed) % (W + 420)) - 210)
        my = H - 55 + int(math.sin(t * 1.4 + k) * 14)
        md.ellipse([mx - 190, my - 45, mx + 190, my + 55], fill=(165, 192, 208, alpha_max))
    canvas.alpha_composite(m.filter(ImageFilter.GaussianBlur(radius=22)))

def get_viseme(cues, local_t):
    for c in cues:
        if c["start"] <= local_t < c["end"]:
            return c["value"]
    return "X"

def render_dialogue_character(orig_sp, meta, t_global, viseme="X", scale_h=1000, night_tint=0.96):
    """
    4x-supersampled Rhubarb lip-sync with auto-sampled cheek skin RGB (humans)
    and real lower-jaw + fangs drop (demons), plus natural curved eyelid blinking.
    """
    sp = orig_sp.copy()
    orig_arr = np.array(orig_sp, dtype=np.uint8)
    orig_alpha = orig_arr[:, :, 3].astype(np.float32) / 255.0

    def sample_skin(cx, cy, rx, ry):
        hs, ws = orig_arr.shape[:2]
        roi = orig_arr[max(0, int(cy-ry-6)):min(hs, int(cy+ry+10)), max(0, int(cx-rx-10)):min(ws, int(cx+rx+10))]
        valid = (roi[:, :, 3] > 200) & (roi[:, :, 0] > 110) & (roi[:, :, 0] < 245) & (roi[:, :, 1] > 70)
        if valid.sum() >= 15:
            med = np.median(roi[valid][:, :3], axis=0)
            return int(med[0]), int(med[1]), int(med[2])
        return tuple(meta.get("skin_rgb", [218, 156, 112]))

    def soft_cover(box, rgb):
        mask = Image.new("L", sp.size, 0)
        ImageDraw.Draw(mask).ellipse(box, fill=255)
        blurred = np.array(mask.filter(ImageFilter.GaussianBlur(radius=1.2)), dtype=np.float32)
        clipped = np.clip(blurred * np.where(orig_alpha > 0.75, 1.0, 0.0), 0, 255).astype(np.uint8)
        patch = Image.new("RGBA", sp.size, (rgb[0], rgb[1], rgb[2], 255))
        patch.putalpha(Image.fromarray(clipped, "L"))
        sp.alpha_composite(patch)

    # 1. Natural eyelid blink
    if meta.get("eyes"):
        bp = meta.get("blink_period", 3.8)
        bo = meta.get("blink_offset", 0.6)
        if ((t_global + bo) % bp) < 0.12:
            for (ex, ey, rx, ry) in meta["eyes"]:
                sr, sg, sb = sample_skin(ex, ey, rx, ry)
                dark_l = (max(0, sr - 135), max(0, sg - 115), max(0, sb - 90), 255)
                soft_cover((ex - rx - 3, ey - ry - 2, ex + rx + 3, ey + ry + 2), (sr, sg, sb))
                ImageDraw.Draw(sp, "RGBA").arc(
                    (ex - rx, ey - max(1, ry // 3), ex + rx, ey + max(4, ry // 2 + 2)),
                    start=8, end=172, fill=dark_l, width=2
                )

    # 2. Lip-sync (Demon full lower-jaw drop OR Human 4x-supersampled comic mouth)
    if meta.get("mouth") and viseme not in ("X", "A"):
        mx, my, mrx, mry = meta["mouth"]
        if meta.get("fang_mouth"):
            drop = {"B": 6, "C": 13, "D": 20, "E": 12, "F": 9, "G": 7, "H": 14}.get(viseme, 12)
            jw, jh = int(mrx * 1.45), int(mry * 4.2)
            jx0, jx1 = max(0, mx - jw), min(sp.width, mx + jw)
            jy0, jy1 = max(0, my), min(sp.height, my + jh)
            lower_jaw = orig_sp.crop((jx0, jy0, jx1, jy1)).copy()
            lw_j, lh_j = lower_jaw.size
            ma = np.ones((lh_j, lw_j), dtype=np.float32)
            fx, fb = max(6, lw_j // 6), max(8, lh_j // 4)
            for ix in range(fx):
                w_f = ix / float(fx)
                ma[:, ix] *= w_f; ma[:, lw_j - 1 - ix] *= w_f
            for iy in range(fb):
                ma[lh_j - 1 - iy, :] *= iy / float(fb)
            lj_a = np.array(lower_jaw.getchannel("A"), dtype=np.float32) * ma
            lower_jaw.putalpha(Image.fromarray(np.clip(lj_a, 0, 255).astype(np.uint8), "L"))
            d = ImageDraw.Draw(sp, "RGBA")
            d.ellipse((mx - int(mrx * 1.05), my - 4, mx + int(mrx * 1.05), my + drop + int(mry * 0.85)),
                      fill=(38, 6, 10, 255), outline=(18, 4, 6, 255), width=2)
            if drop >= 11:
                d.ellipse((mx - int(mrx * 0.58), my + int(drop * 0.45), mx + int(mrx * 0.58), my + drop + int(mry * 0.55)),
                          fill=(112, 24, 30, 235))
            sp.alpha_composite(lower_jaw, (jx0, jy0 + drop))
        else:
            sr, sg, sb = sample_skin(mx, my, mrx, mry)
            soft_cover((mx - mrx - 3, my - mry, mx + mrx + 3, my + mry + 2), (sr, sg, sb))
            ss = 4
            pw, ph = int((mrx * 2 + 12) * ss), int((mry * 3 + 12) * ss)
            mp = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
            md = ImageDraw.Draw(mp, "RGBA")
            cx_p, cy_p = pw // 2, ph // 2
            wx, wy = {"B": (0.88, 0.55), "C": (0.95, 1.05), "D": (1.00, 1.48), "E": (0.64, 1.12),
                      "F": (0.54, 1.05), "G": (0.86, 0.62), "H": (0.88, 0.95)}.get(viseme, (0.85, 0.90))
            rx_s, ry_s = max(14, int(round(mrx * wx * ss))), max(10, int(round(mry * wy * ss)))
            box_m = (cx_p - rx_s, cy_p - int(ry_s * 0.52), cx_p + rx_s, cy_p + int(ry_s * 0.88))
            md.ellipse(box_m, fill=(102, 34, 30, 255), outline=(48, 22, 18, 255), width=max(3, int(1.6 * ss)))
            if viseme in ("C", "D", "H", "E"):
                md.ellipse((cx_p - int(rx_s * 0.62), cy_p + int(ry_s * 0.14), cx_p + int(rx_s * 0.62), cy_p + int(ry_s * 0.80)),
                           fill=(186, 92, 84, 255))
            if viseme in ("B", "C", "D", "G", "H"):
                th_h = max(5, int(ry_s * (0.45 if viseme in ("B", "G") else 0.30)))
                t_top = cy_p - int(ry_s * 0.44)
                md.rounded_rectangle((cx_p - int(rx_s * 0.74), t_top, cx_p + int(rx_s * 0.74), t_top + th_h),
                                     radius=max(3, th_h // 2), fill=(255, 248, 236, 255))
            md.ellipse(box_m, outline=(48, 22, 18, 255), width=max(3, int(1.5 * ss)))
            sp.alpha_composite(mp.resize((pw // ss, ph // ss), Image.Resampling.LANCZOS), (int(mx - pw // (2 * ss)), int(my - ph // (2 * ss))))

    if night_tint < 0.99:
        sp = night_grade(sp, night_tint * 0.94, night_tint * 0.99, min(1.06, night_tint * 1.09))
    nw = max(1, int(round(sp.width * (scale_h / sp.height))))
    return sp.resize((nw, int(round(scale_h))), Image.Resampling.LANCZOS)

def render_shrine_door_entry(bg_rgb, walker_sp, u, t_global):
    """Forward-facing character walking up stone steps into the arched stone shrine door, then closing door."""
    bg = bg_rgb.resize((W, H), Image.Resampling.LANCZOS).convert("RGBA")
    # Arch doorway region in 1280x720 scaled kalighat_ruin_shrine.png: x=890..1080, y=245..585
    dx0, dy0, dx1, dy1 = 892, 248, 1082, 588
    # Dark interior behind door
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov, "RGBA")
    # Walk from steps (x=760, y=675, h=320) -> inside arch (x=990, y=575, h=250)
    wu = min(1.0, u / 0.76)
    wx = int(760 + (992 - 760) * wu)
    wy = int(675 + (575 - 675) * wu)
    wh = int(320 - 75 * wu)
    bob = abs(math.sin(t_global * 8.0)) * 5.0 if wu < 0.98 else 0.0
    if u < 0.82:
        ww = max(1, int(round(walker_sp.width * (wh / walker_sp.height))))
        w_im = night_grade(walker_sp.resize((ww, wh), Image.Resampling.LANCZOS), 0.88, 0.92, 1.02)
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        layer.alpha_composite(w_im, (int(wx - ww / 2), int(wy - wh - bob)))
        # Fade character smoothly as they step inside the dark doorway
        if wu > 0.65:
            fade = max(0.0, 1.0 - (wu - 0.65) / 0.35)
            la = np.array(layer, dtype=np.float32); la[:, :, 3] *= fade
            layer = Image.fromarray(la.astype(np.uint8), "RGBA")
        bg.alpha_composite(layer)
    # Heavy wooden door swinging shut on u > 0.74
    if u > 0.74:
        cu = min(1.0, (u - 0.74) / 0.22)
        dw = int((dx1 - dx0) * cu)
        od.rectangle([dx0, dy0 + 35, dx0 + dw, dy1], fill=(42, 28, 18, 245), outline=(18, 12, 8, 255), width=3)
        bg.alpha_composite(ov)
    return bg
