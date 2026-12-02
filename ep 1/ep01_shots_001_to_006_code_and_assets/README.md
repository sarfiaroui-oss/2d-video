# Episode 01 (Kaale Kuan Ka Raaz) — Complete 2D Studio Code & Assets (SHOT_001 to SHOT_006)

This self-contained package includes all Python scripts, studio engine helpers, sliced PNG sprites, backgrounds, locked Hindi TTS WAV audio files, and Rhubarb Lip Sync JSON cues used to render SHOT_001 through SHOT_006 (100% CPU, zero AI video generation).

## Folder Structure
- `scripts/build_s003_s006_assets.py` — Slices sprite sheets on `#FFFFFF` via border flood-fill, prepares 1280x720 backgrounds, runs Rhubarb phonetic lip-sync, and builds 20px mouth-measurement grids.
- `scripts/render_ep01_s003_to_s006.py` — Core 4x-supersampled Rhubarb lip-sync renderer, procedural SFX synthesizer, FFmpeg loudnorm mastering (`highpass=f=45,loudnorm=I=-16:TP=-1.5:LRA=8`), and SHOT_003–SHOT_006 renderers.
- `scripts/fix_s003_s004.py` — Updated SHOT_003 renderer with grounded floor contact shadows & squash-and-stretch.
- `scripts/fix_s004_table.py` — Updated SHOT_004 renderer with full-width seamless wooden map table & aligned well highlight.
- `scripts/studio_engine.py` — Reusable Kalighat 2D studio engine (walk/run/chase cycles, spinning vehicle wheels, 4x lip-sync, demonic lower-jaw drop).
- `STUDIO_ANIMATION_PLAYBOOK.md` — Full production guide & guardrails.
- `assets/ep01_kaale_kuan/bgs/` — Clean 1280x720 background PNGs (`CITY_HOME_LIVING.png`, `CITY_HOME_DOOR.png`, `CITY_STREET_OUTSIDE.png`, `SUV_INTERIOR_S006.png`).
- `assets/ep01_kaale_kuan/s001_sprites/`, `s002_sprites/`, `s003_sprites/`, `s004_sprites/`, `s005_sprites/` — Clean alpha-extracted character & prop PNGs.
- `assets/ep01_kaale_kuan/audio/` — Locked `hi-IN` Hindi TTS WAV files for SHOT_001–SHOT_006.
- `assets/ep01_kaale_kuan/rhubarb/` — Pre-computed Rhubarb Lip Sync v1.14.0 phonetic JSON cues.

## Requirements
1. Python 3.10+ with: `pip install -r requirements.txt` (`pillow`, `numpy`, `scipy`)
2. `ffmpeg` on PATH
3. `rhubarb` (Rhubarb Lip Sync v1.14.0) if generating cues for new audio clips

## Quick Run
```bash
pip install -r requirements.txt
python3 scripts/render_ep01_s003_to_s006.py
python3 scripts/fix_s003_s004.py
python3 scripts/fix_s004_table.py
```
