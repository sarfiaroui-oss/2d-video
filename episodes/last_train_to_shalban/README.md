# Last Train to Shalban

Anika and Kabir arrive in a Bengali village by train. Parul and Nirmal tell them that the service ended twenty years ago. They take their car to Anika’s ancestral house, where a familiar voice calls her to an empty seat.

The short runs for one minute at 1280 × 720 and 30 fps. The dialogue is in Hindi with English subtitles.

[Download the rendered MP4](output/last_train_to_shalban.mp4)

## Render locally

Use Python 3.11 or 3.12 and FFmpeg with libx264 and AAC enabled. Install the dependencies from this episode directory. The renderer imports the Kalighat studio engine from the reference folder.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/render_shalban_60s.py --smoke-test
python src/render_shalban_60s.py --output output/last_train_to_shalban.mp4
```

The smoke test saves `output/shalban_qa.jpg` with one frame per shot.

## Edit the episode

- Set dialogue and subtitle timing in `episode.json`. The corresponding WAVs and Rhubarb cue files are included.
- Update the cast reference, two six-pose sheets or vehicle artwork, then run `python src/prepare_shalban_assets.py` to regenerate the alpha sprites. `artwork_prompts.json` contains the prompts for the final artwork.
- Adjust the locomotive and coach motion, coded bogies, rails, station sign, car movement and camera cuts in `src/render_shalban_60s.py`. The procedural rail, rain, road and house sounds are timed in `src/shalban_audio.py`.
- To regenerate a changed line, install `piper-tts`, obtain the three `hi_IN` medium voices named in `episode.json`, and run `python src/prepare_shalban_assets.py --models /path/to/models --rhubarb /path/to/rhubarb`. The preparation step uses Rhubarb 1.14.0’s phonetic mode. [Piper voice files](https://huggingface.co/rhasspy/piper-voices/tree/main/hi/hi_IN) · [Rhubarb releases](https://github.com/DanielSWolf/rhubarb-lip-sync/releases)
