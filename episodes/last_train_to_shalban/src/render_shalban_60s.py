#!/usr/bin/env python3
"""Render Last Train to Shalban through the Kalighat CPU animation engine."""

import argparse
from functools import lru_cache
import json
import math
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps

from prepare_shalban_assets import ASSETS, ROOT
from shalban_audio import build_master_soundtrack
from studio_engine import (
    H, W, add_fg_mist, get_viseme, make_mirror_tile, make_wheel_disc,
    night_grade, render_bg_ken_burns, render_dialogue_character, scroll_bg,
)

FPS = 30
DURATION = 60
TRAIN_WHEEL_RADIUS = 21
RESAMPLE = Image.Resampling.LANCZOS
PASSENGERS = ("anika", "kabir")
ACTORS = (*PASSENGERS, "parul", "nirmal")


def clamp(value):
    return max(0.0, min(1.0, value))


def smooth(value):
    u = clamp(value)
    return u * u * (3 - 2 * u)


def lerp(start, end, u):
    return start + (end - start) * u


@lru_cache(maxsize=12)
def font(size, family="DejaVuSans.ttf"):
    try:
        return ImageFont.truetype(family, size)
    except OSError:
        return ImageFont.load_default(size=size)


def scaled(image, width):
    return image.resize((width, round(width * image.height / image.width)), RESAMPLE)


def centered(canvas, sprite, x, y):
    canvas.alpha_composite(sprite, (round(x - sprite.width / 2), round(y - sprite.height / 2)))


@lru_cache(maxsize=24)
def bloom(width, height, rgb, opacity):
    yy, xx = np.ogrid[-1:1:complex(0, height), -1:1:complex(0, width)]
    alpha = np.maximum(0, np.exp(-4.6 * (xx * xx + yy * yy)) - 0.012)
    image = Image.new("RGBA", (width, height), rgb)
    image.putalpha(Image.fromarray((alpha * opacity).astype(np.uint8)))
    return image


@lru_cache(maxsize=4)
def beam(length, height):
    fx = np.linspace(0, 1, length)
    fy = np.linspace(-1, 1, height)[:, None]
    width = 0.035 + 0.78 * fx
    cone = np.exp(-2.1 * (fy / width) ** 2) * (1 - fx) ** 1.62
    layer = Image.new("RGBA", (length, height), (252, 204, 124))
    layer.putalpha(Image.fromarray((cone * 103).astype(np.uint8)))
    return layer


def cast_headlight(canvas, x, y, t, length):
    light = beam(length, 132)
    canvas.alpha_composite(light, (round(x), round(y - light.height / 2)))
    opacity = round((157 + 11 * math.sin(17 * t) + 6 * math.sin(34.4 * t)) / 5) * 5
    centered(canvas, bloom(66, 56, (255, 220, 151), opacity), x, y)


@lru_cache(maxsize=104)
def train_wheel(angle):
    size = 102
    im = Image.new("RGBA", (size, size))
    d = ImageDraw.Draw(im)
    d.ellipse((1, 1, size - 2, size - 2), fill="#131c23", outline="#080e14", width=5)
    d.ellipse((10, 10, size - 11, size - 11), fill="#303d44", outline="#758186", width=4)
    d.ellipse((18, 18, size - 19, size - 19), fill="#19262f", outline="#46545a", width=5)
    center = (size - 1) / 2
    for i in range(7):
        theta = math.tau * i / 7
        x, y = center + 33 * math.cos(theta), center + 33 * math.sin(theta)
        d.line((center, center, x, y), fill="#6c7574", width=7)
    d.ellipse((40, 40, 62, 62), fill="#546067", outline="#9eaa9e", width=3)
    diameter = 2 * TRAIN_WHEEL_RADIUS
    return im.rotate(-angle, Image.Resampling.BICUBIC).resize((diameter, diameter), RESAMPLE)


def closed_door():
    width, height = 99, 156
    im = Image.new("RGBA", (width, height), (28, 39, 38, 255))
    d = ImageDraw.Draw(im)
    rng = np.random.default_rng(19)
    for x in range(width):
        grain = int(rng.integers(-6, 7))
        d.line((x, 0, x, height), fill=(29 + grain, 38 + grain, 34 + grain, 255))
    for x in range(7, width, 11):
        d.line((x, 0, x, height), fill="#161e21", width=2)
    for x in (7, 54):
        d.rectangle((x, 51, x + 37, 132), outline="#48504a", width=2)
        d.rectangle((x + 3, 55, x + 34, 129), outline="#171f20", width=2)
    d.line((width // 2, 0, width // 2, height), fill="#0a1214", width=2)
    d.ellipse((39, 90, 46, 98), fill="#908063", outline="#272b2b", width=2)
    d.ellipse((55, 90, 62, 98), fill="#908063", outline="#272b2b", width=2)
    mask = Image.new("L", (width, height))
    m = ImageDraw.Draw(mask)
    m.ellipse((0, 0, width - 1, 92), fill=255)
    m.rectangle((0, 46, width - 1, height), fill=255)
    im.putalpha(mask)
    return im


def draw_train_tracks(canvas):
    d = ImageDraw.Draw(canvas)
    for x in range(-65, W + 40, 63):
        d.polygon([(x, 573), (x + 24, 573), (x + 44, 643), (x + 9, 643)],
                  fill="#201f21", outline="#0e1621")
        d.line((x + 10, 641, x + 43, 641), fill="#394147", width=2)
    for y in (585, 619):
        d.rectangle((0, y - 1, W, y + 7), fill="#151c24")
        d.rectangle((0, y, W, y + 2), fill="#77888c")
        d.line((0, y + 3, W, y + 3), fill="#40515e")


def station_graphics(canvas):
    d = ImageDraw.Draw(canvas)
    sign = (116, 286, 252, 341)
    d.rounded_rectangle(sign, radius=3, fill="#c3a66c", outline="#5d543a", width=3)
    d.rectangle((121, 291, 247, 336), outline="#917c53", width=1)
    d.text((184, 313), "SHALBAN", font=font(21, "DejaVuSans-Bold.ttf"), fill="#272822", anchor="mm")
    for x in (123, 244):
        d.ellipse((x - 1, 312, x + 2, 315), fill="#4e4331")
    x, y, radius = 832, 285, 17
    d.ellipse((x - radius, y - radius, x + radius, y + radius), fill="#c2b89b", outline="#343833", width=3)
    d.line((x - 8, y + 5, x, y, x, y - 10), fill="#343631", width=2)


class Episode:
    def __init__(self):
        self.spec = json.loads((ROOT / "episode.json").read_text(encoding="utf-8"))
        self.dialogue = self.spec["dialogue"]
        self.cues = {
            line["id"]: json.loads((ASSETS / "rhubarb" / f"{line['id']}.json").read_text())["mouthCues"]
            for line in self.dialogue
        }
        self.rigs = json.loads((ASSETS / "char_rig_meta.json").read_text())
        self.actors = {name: self.open_image(f"chars/{name}.png") for name in ACTORS}
        self.walks = {}
        for name in PASSENGERS:
            frames = []
            for i in range(6):
                source = self.open_image(f"studio_cycles/{name}_walk_{i}.png")
                alpha = np.asarray(source.getchannel("A"))
                ys, xs = np.where(alpha[:round(source.height * 0.19)] > 190)
                anchor = float(np.median(xs)) if len(ys) else source.width / 2
                feet = source.getchannel("A").getbbox()[3]
                frames.append((night_grade(source, 0.86, 0.96, 1.07), anchor, feet))
            self.walks[name] = frames
        self.backgrounds = {
            name: ImageOps.fit(self.open_image(f"bgs/{name}.png").convert("RGB"), (W, H), RESAMPLE)
            for name in ("station", "village", "aerial", "house", "interior")
        }
        self.station = self.backgrounds["station"].convert("RGBA")
        station_graphics(self.station)
        self.tracks = self.station.copy()
        draw_train_tracks(self.tracks)
        self.road_tile = make_mirror_tile(ASSETS / "bgs" / "road.png")
        self.locomotive = night_grade(scaled(self.open_image("studio_cycles/locomotive.png"), 914), 0.89, 0.99, 1.12)
        self.coach = night_grade(scaled(self.open_image("studio_cycles/coach.png"), 976), 0.89, 0.99, 1.12)
        self.car = night_grade(scaled(self.open_image("studio_cycles/car.png"), 560), 0.89, 0.98, 1.11)
        self.car_wheel_centers = [
            (round(self.car.width * fraction), round(self.car.height * 0.79))
            for fraction in (0.201, 0.829)
        ]
        self.car_wheel_radius = 47
        self.car_wheels = [make_wheel_disc(self.car, center, self.car_wheel_radius) for center in self.car_wheel_centers]
        self.door = closed_door()
        rng = np.random.default_rng(87)
        self.rain = list(zip(rng.uniform(0, W, 143), rng.uniform(0, H, 143),
                             rng.uniform(9, 28, 143), rng.uniform(275, 680, 143), strict=True))

    @staticmethod
    def open_image(path):
        with Image.open(ASSETS / path) as source:
            return source.convert("RGBA")

    @lru_cache(maxsize=96)
    def portrait(self, name, shape, blink, height):
        rig = self.rigs[name]
        phase = 0.055 if blink else 0.35
        return render_dialogue_character(
            self.actors[name], rig, phase - rig["blink_offset"],
            viseme=shape, scale_h=height, night_tint=0.945,
        )

    def actor(self, canvas, name, t, line, x, y, height):
        rig = self.rigs[name]
        live = line and line["speaker"] == name
        shape = get_viseme(self.cues[line["id"]], t - line["start"]) if live else "X"
        blink = (t + rig["blink_offset"]) % rig["blink_period"] < 0.12
        sprite = self.portrait(name, shape, blink, height)
        bob = math.sin(t * 2.3 + rig["blink_offset"]) * 1.55
        canvas.alpha_composite(sprite, (round(x - sprite.width / 2), round(y + bob)))

    @lru_cache(maxsize=64)
    def walk_pose(self, name, frame, height):
        source, anchor, foot = self.walks[name][frame]
        ratio = height / source.height
        sprite = source.resize((round(source.width * ratio), height), RESAMPLE)
        return sprite, anchor * ratio, foot * ratio

    def walker(self, canvas, name, x, y, height, cycle, moving=True):
        index = int(cycle) % 6 if moving else 1
        sprite, anchor, feet = self.walk_pose(name, index, max(8, round(height / 4) * 4))
        centered(canvas, bloom(105, 20, (5, 9, 13), 149), x, y - 1)
        bounce = 1.85 * abs(math.sin(math.pi * cycle / 3)) if moving else 0
        canvas.alpha_composite(sprite, (round(x - anchor), round(y - feet - bounce)))

    @lru_cache(maxsize=8)
    def mist(self, quarter, density):
        layer = Image.new("RGBA", (W, H))
        add_fg_mist(layer, quarter / 4, speed=104, alpha_max=density)
        return layer.crop((0, H - 161, W, H))

    def weather(self, canvas, t, rain_strength, mist_density=0):
        if mist_density:
            canvas.alpha_composite(self.mist(int(t * 4), mist_density), (0, H - 161))
        if not rain_strength:
            return
        layer = Image.new("RGBA", (W, H))
        draw = ImageDraw.Draw(layer)
        for x, y, length, speed in self.rain:
            x = (x - 0.31 * speed * t) % (W + 20)
            y = (y + speed * t) % (H + 25) - 20
            alpha = round(rain_strength * (19 + length * 1.5))
            draw.line((x, y, x - length * 0.33, y + length),
                      fill=(170, 206, 226, alpha), width=1)
        canvas.alpha_composite(layer)

    def train_unit(self, canvas, image, x, rail, travel):
        if x >= W or x + image.width <= 0:
            return
        y = rail - 31 - image.height
        centered(canvas, bloom(min(W, image.width + 12), 40, (2, 6, 12), 168),
                 x + image.width / 2, rail + 1)
        centers = [x + image.width * p for p in (0.16, 0.225, 0.77, 0.835)]
        bogies = ImageDraw.Draw(canvas)
        for a, b in (centers[:2], centers[2:]):
            bogies.rounded_rectangle((a - 19, rail - 41, b + 19, rail - 17), radius=3,
                                     fill="#192126", outline="#40515b", width=2)
        wheel = train_wheel(round(math.degrees(travel / TRAIN_WHEEL_RADIUS) / 4) * 4 % 360)
        for cx in centers:
            centered(canvas, wheel, cx, rail - TRAIN_WHEEL_RADIUS)
        canvas.alpha_composite(image, (round(x), round(y)))

    def arrival(self, t):
        canvas = self.tracks.copy()
        travel = 1570 * (1 - (1 - clamp(t / 8.42)) ** 1.82)
        nose = 38 + travel
        engine_x = nose - self.locomotive.width
        for i in (2, 1):
            self.train_unit(canvas, self.coach, engine_x - i * (self.coach.width + 4), 619, travel)
        self.train_unit(canvas, self.locomotive, engine_x, 619, travel)
        lamp_x = engine_x + self.locomotive.width * 0.962
        lamp_y = 619 - 31 - self.locomotive.height * 0.66
        cast_headlight(canvas, lamp_x, lamp_y, t, 440)
        if t > 3.65:
            centered(canvas, bloom(356, 45, (216, 174, 103), 77), lamp_x + 68, 637)
        self.weather(canvas, t, 0.83, 27)
        strength = smooth((t - 0.72) / 0.55) * smooth((5.65 - t) / 0.68)
        if strength > 0:
            title = Image.new("RGBA", (W, 160))
            d = ImageDraw.Draw(title)
            d.text((72, 62), self.spec["title"], font=font(47, "DejaVuSerif-Bold.ttf"),
                   fill=(242, 228, 200, round(255 * strength)), stroke_width=2,
                   stroke_fill=(8, 20, 32, round(240 * strength)))
            canvas.alpha_composite(title, (0, 0))
        if t >= 5.9:
            # Cut closer on the coupling and wheels as the brakes come on.
            crop_width, crop_height = 884, 497
            left = round(max(0, min(W - crop_width, engine_x - 408)))
            canvas = canvas.crop((left, 221, left + crop_width, 221 + crop_height)).resize((W, H), RESAMPLE)
        return canvas

    def platform(self, t, line):
        if t < 11.7:
            u = smooth((t - 8.42) / (11.7 - 8.42))
            canvas = self.tracks.copy()
            self.walker(canvas, "kabir", lerp(371, 597, u), 458, 173, (t - 8.42) * 6.6)
            self.walker(canvas, "anika", lerp(469, 704, u), 470, 162, (t - 8.42) * 6.6 + 1.6)
        else:
            canvas = render_bg_ken_burns(self.tracks, (t - 11.7) / 3.9, 1.10, 1.19)
            self.actor(canvas, "kabir", t, line, 330, 302, 456)
            self.actor(canvas, "anika", t, line, 608, 184, 557)
        self.weather(canvas, t, 0.48, 12)
        return canvas

    def village(self, t, line):
        base = self.backgrounds["village"]
        if t < 17.6:
            canvas = render_bg_ken_burns(base, (t - 15.6) / 2, 1.01, 1.05).convert("RGBA")
            self.actor(canvas, "kabir", t, line, 204, 356, 396)
            self.actor(canvas, "anika", t, line, 409, 368, 385)
            self.actor(canvas, "nirmal", t, line, 1019, 331, 404)
            self.actor(canvas, "parul", t, line, 842, 390, 355)
        elif t < 21.7:
            canvas = render_bg_ken_burns(base, (t - 17.6) / 4.1, 1.10, 1.17).convert("RGBA")
            self.actor(canvas, "nirmal", t, line, 1093, 300, 425)
            self.actor(canvas, "parul", t, line, 782, 200, 533)
        elif t < 25.15:
            canvas = render_bg_ken_burns(base, (t - 21.7) / 3.45, 1.12, 1.20).convert("RGBA")
            self.actor(canvas, "anika", t, line, 170, 294, 441)
            self.actor(canvas, "kabir", t, line, 562, 167, 569)
        else:
            canvas = render_bg_ken_burns(base, (t - 25.15) / 5.85, 1.14, 1.26).convert("RGBA")
            self.actor(canvas, "parul", t, line, 1008, 351, 407)
            self.actor(canvas, "nirmal", t, line, 757, 160, 586)
        self.weather(canvas, t, 0.22)
        return canvas

    @lru_cache(maxsize=120)
    def spinning_car_wheel(self, index, angle):
        return self.car_wheels[index].rotate(-angle, Image.Resampling.BICUBIC)

    def drive(self, t):
        local = t - 31
        x = lerp(245, 802, smooth(local / 8.2)) - self.car.width / 2
        road_distance = local * 172 + 180 * smooth(local / 5.1)
        canvas = scroll_bg(self.road_tile, road_distance).convert("RGBA")
        y = 611 - self.car.height + 2.3 * math.sin(12 * local) + 0.9 * math.sin(31 * local)
        centered(canvas, bloom(614, 46, (13, 16, 22), 195), x + self.car.width / 2, 612)
        lamp_x = x + self.car.width * 0.985
        lamp_y = y + self.car.height * 0.49
        cast_headlight(canvas, lamp_x, lamp_y, t, 501)
        centered(canvas, bloom(424, 66, (243, 184, 99), 88), lamp_x + 80, 588)
        canvas.alpha_composite(self.car, (round(x), round(y)))
        angle = round(math.degrees(road_distance / self.car_wheel_radius) / 4) * 4 % 360
        for i, (cx, cy) in enumerate(self.car_wheel_centers):
            centered(canvas, self.spinning_car_wheel(i, angle), x + cx, y + cy)
        self.weather(canvas, t, 1.03, 30)
        return canvas

    def aerial(self, t):
        canvas = self.backgrounds["aerial"].convert("RGBA")
        u = clamp((t - 39.2) / 6)
        # Screen coordinates of the driveway on the aerial plate.
        knots = [0, 0.25, 0.46, 0.67, 1]
        x = np.interp(u, knots, [117, 390, 354, 417, 670])
        y = np.interp(u, knots, [719, 621, 553, 515, 481])
        next_x = np.interp(min(1, u + 0.012), knots, [117, 390, 354, 417, 670])
        next_y = np.interp(min(1, u + 0.012), knots, [719, 621, 553, 515, 481])
        theta = math.atan2(next_y - y, next_x - x)
        dx, dy = math.cos(theta), math.sin(theta)
        centered(canvas, bloom(128, 78, (240, 191, 124), 103), x + 34 * dx, y + 34 * dy)
        vehicle = Image.new("RGBA", (41, 20))
        d = ImageDraw.Draw(vehicle)
        d.rounded_rectangle((1, 2, 37, 18), radius=5, fill="#784743", outline="#221e25", width=2)
        d.rounded_rectangle((10, 4, 29, 16), radius=4, fill="#c2ad88", outline="#675b53")
        d.rectangle((26, 5, 31, 15), fill="#354857")
        d.ellipse((34, 4, 40, 9), fill="#ffeeaf")
        d.ellipse((34, 12, 40, 17), fill="#ffe59e")
        centered(canvas, vehicle.rotate(-math.degrees(theta), Image.Resampling.BICUBIC, expand=True), x, y)
        canvas = render_bg_ken_burns(canvas, u, 1.005, 1.11)
        self.weather(canvas, t, 0.37)
        return canvas

    def house(self, t):
        canvas = self.backgrounds["house"].convert("RGBA")
        opening = smooth((t - 52.03) / 1.17)
        if opening < 0.998:
            left, top = 832, 302
            width = self.door.width // 2
            panel_width = max(1, round(width * (1 - opening)))
            first = self.door.crop((0, 0, width, self.door.height))
            second = self.door.crop((width, 0, self.door.width, self.door.height))
            canvas.alpha_composite(first.resize((panel_width, self.door.height), RESAMPLE), (left, top))
            canvas.alpha_composite(second.resize((panel_width, self.door.height), RESAMPLE),
                                   (left + self.door.width - panel_width, top))
        ring = math.exp(-max(0, t - 51.15) * 2.8) if t >= 51.15 else 0
        if ring > 0.12:
            centered(canvas, bloom(145, 170, (238, 155, 65), 138), 973, 346)
        u = smooth((t - 45.2) / 5.68)
        moving = t < 50.88
        self.walker(canvas, "anika", lerp(424, 809, u), lerp(652, 524, u),
                    lerp(254, 177, u), (t - 45.2) * 6.2, moving)
        self.walker(canvas, "kabir", lerp(279, 688, u), lerp(684, 552, u),
                    lerp(270, 188, u), (t - 45.2) * 6.2 + 2.2, moving)
        self.weather(canvas, t, 0.67, 17)
        return canvas

    def interior(self, t):
        canvas = self.backgrounds["interior"].convert("RGBA")
        centered(canvas, bloom(292, 269, (235, 150, 71), 41), 181, 381 + 2.3 * math.sin(t * 14))
        canvas = render_bg_ken_burns(canvas, (t - 53.2) / 6.8, 1.01, 1.15)
        if t > 58.58:
            canvas = Image.blend(canvas, Image.new("RGBA", (W, H), "#04080d"), smooth((t - 58.58) / 1.39))
        return canvas

    def render(self, t):
        line = next((line for line in self.dialogue if line["start"] <= t < line["end"]), None)
        if t < 8.42:
            canvas = self.arrival(t)
        elif t < 15.6:
            canvas = self.platform(t, line)
        elif t < 31:
            canvas = self.village(t, line)
        elif t < 39.2:
            canvas = self.drive(t)
        elif t < 45.2:
            canvas = self.aerial(t)
        elif t < 53.2:
            canvas = self.house(t)
        else:
            canvas = self.interior(t)
        if line:
            subtitle = line["subtitle"]
            fnt = font(32, "DejaVuSans-Bold.ttf")
            rows = subtitle.splitlines()
            width = round(max(fnt.getlength(row) for row in rows)) + 36
            height = 21 + 40 * len(rows)
            subtitle_panel = Image.new("RGBA", (width, height))
            d = ImageDraw.Draw(subtitle_panel)
            d.rounded_rectangle((0, 0, width - 1, height - 1), 7, fill=(8, 13, 21, 207))
            for i, row in enumerate(rows):
                d.text((width / 2, 30 + 40 * i), row, font=fnt, fill="#fff4db", anchor="mm")
            canvas.alpha_composite(subtitle_panel, ((W - width) // 2, H - height - 37))
        return canvas.convert("RGB")


def smoke_test(episode, output):
    shots = (
        (6.72, "Train arrives"), (10.27, "On the platform"), (12.63, "Anika"),
        (16.33, "Village meeting"), (19.11, "Parul"), (23.28, "Kabir"),
        (27.21, "Nirmal’s warning"), (34.46, "Driving to the house"), (42.59, "Aerial approach"),
        (48.75, "Courtyard"), (52.79, "The door"), (56.34, "The empty seat"),
    )
    thumb_width, thumb_height = 416, 234
    sheet = Image.new("RGB", (3 * (thumb_width + 12) + 12, 4 * (thumb_height + 37) + 12), "#101820")
    draw = ImageDraw.Draw(sheet)
    for index, (t, label) in enumerate(shots):
        x, y = 12 + index % 3 * (thumb_width + 12), 12 + index // 3 * (thumb_height + 37)
        sheet.paste(episode.render(t).resize((thumb_width, thumb_height), RESAMPLE), (x, y))
        draw.text((x + 3, y + thumb_height + 7), f"{t:05.2f}s  {label}", font=font(16), fill="#ddd8c7")
    output.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(output, quality=94)
    print(f"QA contact sheet saved to {output}", flush=True)


def render_video(episode, output):
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="render-shalban-", dir=output.parent) as scratch:
        scratch = Path(scratch)
        soundtrack, picture, final = (scratch / name for name in ("master.wav", "picture.mp4", "final.mp4"))
        build_master_soundtrack(soundtrack, ASSETS, episode.dialogue, DURATION)
        command = [
            "ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo",
            "-pixel_format", "rgb24", "-video_size", f"{W}x{H}", "-framerate", str(FPS), "-i", "pipe:0",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "veryfast",
            "-threads", "4", str(picture),
        ]
        with subprocess.Popen(command, stdin=subprocess.PIPE) as ffmpeg:
            for frame in range(FPS * DURATION):
                ffmpeg.stdin.write(episode.render(frame / FPS).tobytes())
                if frame % (FPS * 10) == 0:
                    print(f"Rendered {frame // FPS:02d}/{DURATION}s", flush=True)
            ffmpeg.stdin.close()
            if ffmpeg.wait():
                raise RuntimeError("FFmpeg video encoding failed")
        subprocess.run(
            ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(picture), "-i", str(soundtrack),
             "-c:v", "copy", "-af", "volume=-0.4dB", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
             "-map", "0:v:0", "-map", "1:a:0", "-t", str(DURATION), str(final)],
            check=True,
        )
        os.replace(final, output)
    print(f"Saved {output}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--smoke-test", action="store_true", help="Write the shot-by-shot QA contact sheet")
    parser.add_argument("--output", type=Path, help="Output MP4 or smoke-test JPEG")
    args = parser.parse_args()
    episode = Episode()
    if args.smoke_test:
        smoke_test(episode, args.output or ROOT / "output" / "shalban_qa.jpg")
    else:
        render_video(episode, args.output or ROOT / "output" / "last_train_to_shalban.mp4")


if __name__ == "__main__":
    main()
