"""Cut the approved reference sheets and build voice and Rhubarb assets."""

import argparse
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
REFERENCE_SOURCE = ROOT.parents[1] / "ref" / "kalighat_studio_60s_package" / "src"
if REFERENCE_SOURCE.is_dir():
    sys.path.insert(0, str(REFERENCE_SOURCE))

from studio_engine import clean_rgba_sheet, slice_6frame_sheet


def prepare_art():
    chars = ASSETS / "chars"
    cycles = ASSETS / "studio_cycles"
    chars.mkdir(exist_ok=True)
    cycles.mkdir(exist_ok=True)
    cast = clean_rgba_sheet(ASSETS / "refs" / "shalban_cast.png")
    half_width, half_height = cast.width // 2, cast.height // 2
    for index, name in enumerate(("anika", "kabir", "parul", "nirmal")):
        left = (index % 2) * half_width
        top = (index // 2) * half_height
        portrait = cast.crop((left, top, left + half_width, top + half_height))
        portrait.crop(portrait.getchannel("A").getbbox()).save(chars / f"{name}.png")
    for actor in ("anika", "kabir"):
        sheet_path = ASSETS / "raw_sheets" / f"{actor}_walk.png"
        slice_6frame_sheet(sheet_path, cycles, f"{actor}_walk", target_h=370)

    train = clean_rgba_sheet(ASSETS / "raw_sheets" / "train.png")
    row_coverage = np.count_nonzero(np.asarray(train.getchannel("A")), axis=1)
    center_start, center_end = int(train.height * 0.40), int(train.height * 0.60)
    center_rows = row_coverage[center_start:center_end]
    split = center_start + round(float(np.median(np.flatnonzero(center_rows == center_rows.min()))))
    for name, rows in (("locomotive", (0, split)), ("coach", (split, train.height))):
        body = train.crop((0, rows[0], train.width, rows[1]))
        body.crop(body.getchannel("A").getbbox()).save(cycles / f"{name}.png")
    car = Image.open(ASSETS / "raw_sheets" / "car.png").convert("RGBA")
    visible = car.getchannel("A").point(lambda alpha: alpha if alpha >= 24 else 0)
    car.putalpha(visible)
    car.crop(visible.getbbox()).save(cycles / "car.png")


def prepare_dialogue(models, rhubarb):
    spec = json.loads((ROOT / "episode.json").read_text(encoding="utf-8"))
    audio_dir, cue_dir = ASSETS / "audio", ASSETS / "rhubarb"
    audio_dir.mkdir(exist_ok=True)
    cue_dir.mkdir(exist_ok=True)
    pitch_ratio = {"parul": 0.94, "grandmother": 0.88, "nirmal": 0.96}
    with TemporaryDirectory() as scratch:
        raw = Path(scratch) / "line.wav"
        for line in spec["dialogue"]:
            model = models / f"hi_IN-{line['voice']}-medium.onnx"
            audio = audio_dir / f"{line['id']}.wav"
            cues = cue_dir / f"{line['id']}.json"
            subprocess.run(
                [sys.executable, "-m", "piper", "-m", str(model), "-f", str(raw)],
                input=line["hindi"] + "\n", text=True, check=True,
            )
            with wave.open(str(raw), "rb") as source:
                rate = source.getframerate()
                duration = source.getnframes() / rate
            usable = line["end"] - line["start"] - 0.10
            pitch = pitch_ratio.get(line["speaker"], 1)
            tempo = max(0.94, duration / usable) / pitch
            filters = f"asetrate={round(rate * pitch)},aresample=44100,atempo={tempo:.5f}"
            subprocess.run(
                ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(raw),
                 "-af", filters, "-ac", "1", str(audio)], check=True,
            )
            subprocess.run(
                [str(rhubarb), "-f", "json", "-r", "phonetic", "-o", str(cues), str(audio)],
                check=True,
            )
            alignment = json.loads(cues.read_text(encoding="utf-8"))
            alignment["metadata"]["soundFile"] = audio.name
            cues.write_text(json.dumps(alignment, indent=2) + "\n", encoding="utf-8")
            seconds = alignment["metadata"]["duration"]
            print(f"{line['id']}: {seconds:.2f}s, {len(alignment['mouthCues'])} mouth cues", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--models", type=Path)
    parser.add_argument("--rhubarb", type=Path)
    args = parser.parse_args()
    if bool(args.models) != bool(args.rhubarb):
        parser.error("--models and --rhubarb are used together")
    if args.models:
        prepare_dialogue(args.models, args.rhubarb)
    else:
        prepare_art()
