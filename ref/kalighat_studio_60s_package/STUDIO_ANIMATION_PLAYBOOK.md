# Kalighat Gaon — 2D Studio Horror Animation Playbook (Mistake-Proof Guide)

This package contains **100% of the code, sprite sheets, backgrounds, audio, Rhubarb lip-sync JSONs, and GitHub Actions workflow** used to produce the approved **1-minute Kalighat Gaon studio horror video** (`1280×720`, `30 FPS`, 100% deterministic CPU).

Any human developer or AI agent starting the next episode **MUST follow this exact workflow and guardrail checklist** so the animation style, character consistency, emotional weight, and sound quality match this 1-minute reference without repeating earlier mistakes.

---

## 1. Core Rule: Why This Pipeline Works (and What Is Permanently Canceled)

- **CANCELED (NEVER USE AGAIN):** Cut-apart 7-part paper puppets, Pillow polygon trousers on sarees, static standing sprites scaled up for walking/bike shots, and static calm sprites sliding straight down into quicksand.
- **APPROVED STUDIO STANDARD (ALWAYS USE):**
  1. **Cohesive 6-Frame Hand-Drawn Sprite Sheets (`3 columns × 2 rows` on `#FFFFFF`)** for EVERY repeating physical motion (walking, running, monster chasing) and EVERY emotional progression (panicked quicksand struggle).
  2. **Side-Profile Vehicle Sprites with Separated Spinning Wheels** (`make_wheel_disc`) + suspension bounce + flickering volumetric headlight beam + high-speed mirror-tiled parallax background.
  3. **Close-Up Dialogue Shots with 4x-Supersampled Rhubarb Lip-Sync** (auto-sampled cheek skin RGB, alpha-clipped to the sprite silhouette so zero skin bleeds off the jaw) and **Real Full Lower-Jaw + Fangs Drop** for demonic speakers.
  4. **Multi-Layer Procedural Horror Audio + Locked Voices** mastered with `highpass=f=45,loudnorm=I=-16:TP=-1.5:LRA=8`.

---

## 2. Step-by-Step Production Order for Any New Episode

Follow these 7 steps strictly in order:

### Step 1 — Lock Character Reference Sheets First (Before Generating Anything Else)
Create or gather a single clear reference image showing your main cast (e.g., Vikram in solid dark maroon buttoned vest + dark navy rolled-sleeve shirt + khaki pants + brown boots + stubble; Meera in mustard kameez + maroon dupatta + red bindi; Maya in midnight-blue saree with silver border + long black braid).
- **Mandatory Rule:** Pass that reference image via `image_references` into **EVERY** subsequent sprite sheet, vehicle shot, and action sheet so faces, hair, stubble, bindis, and clothing NEVER drift between shots.

### Step 2 — Generate 16:9 Night Backgrounds (`assets/bgs/`)
Generate clean `16:9` painted backgrounds with **zero characters baked in**:
1. **Scrolling Road BG** (`village_dirt_road_night.png`) — used with `make_mirror_tile()` for infinite seamless horizontal parallax scrolling during bike rides, walks, and chases.
2. **Scrolling Swamp / Forest BG** (`swamp_pond_night.png`) — used with `make_mirror_tile()` for misty walking sequences.
3. **Dialogue Backdrop** (`night_trees_dialogue.png`) — darker atmospheric depth for close-up Rhubarb talking shots.
4. **Landmark / Doorway BG** (`kalighat_ruin_shrine.png`) — distinct architectural landmark (never reuse an earlier hut!) with a clearly visible arched doorway for forward-facing entry (`render_shrine_door_entry`).
5. **Horror Interior BG** (`hut_interior_bones.png`) — dimly lit interior for monster reveals.
6. **Climax Close-Up BG** (`black_swamp_close.png`) — dedicated close-up environment for the climax (e.g., bubbling quicksand surface at `mud_y = 548`).

### Step 3 — Generate Cohesive 6-Frame Sprite Sheets (`assets/raw_sheets/` -> `assets/studio_cycles/`)
Use these exact prompt rules for EVERY motion sheet:
- Aspect ratio: `16:9`, solid pure white `#FFFFFF` background, **ZERO grid lines, ZERO text, ZERO numbers, ZERO shadows, ZERO yellow glow halos** (always add lantern/headlight glows procedurally in Python!).
- Layout: **3 columns × 2 rows** with generous pure white space between all 6 figures so `slice_6frame_sheet()` cleanly separates all 6 connected components.
- **Exact Sheet Types to Generate:**
  1. **Side-Profile Vehicle Sheet** (`bike_side_raw.png`): Full side view facing RIGHT, BOTH spoked wheels 100% visible and NOT cropped at the bottom. Separate front & rear wheels with `make_wheel_disc()` and spin at `~820°/sec`.
  2. **6-Frame Walk Cycle** (`maya_walk_sheet_raw.png`, `vikram_walk_sheet_raw.png`): Top row = Right contact, Down mid-stance, Left passing; Bottom row = Left contact, Down mid-stance, Right passing. If one frame drops a prop (like a lantern), exclude that index via `keep_indices` (e.g. `[0, 2, 4, 3, 5]`) so the prop never flickers!
  3. **6-Frame Terrified Run Cycle** (`vikram_run_sheet_raw.png`): Dynamic forward-leaning sprint with frightened wide-eyed expression and pumping arms; play at `12.5–13.0 poses/sec`.
  4. **6-Frame Monster Chase Cycle** (`dayan_chase_sheet_raw.png`): Hovering/lunging pursuit facing right with billowing hair/clothes and slashing claws; play at `10.5 poses/sec` with eerie vertical hover sine-wave + crimson aura.
  5. **6-Frame Progressive Emotional Action Sheet** (`vikram_sink_sheet_raw.png`): For high-emotion climaxes (like sinking in quicksand), NEVER slide a static standing sprite! Generate 6 progressive emotional poses:
     - Frame 1: Waist-deep sudden shock, arms thrown wide.
     - Frame 2: Chest-deep thrashing, one arm reaching high, other pushing mud (mirror horizontally for left-right thrashing!).
     - Frame 3: Chest-deep head thrown back gasping in terror.
     - Frame 4: Shoulder-deep, BOTH hands reaching frantically toward the sky.
     - Frame 5: Chin-deep terrified eyes + one arm stretching straight up.
     - Frame 6: ONLY the final desperate hand clutching the air before going under.

### Step 4 — Clean Alpha Extraction & Normalization (`src/studio_engine.py`)
- Run `clean_rgba_sheet(path, kill_inner_white=True)` — flood-fills outer white AND clears trapped interior white pockets (`>= 18 px` between arms, spokes, lantern handles) + 1px dilation to eliminate white cutout halos.
- Normalize every frame in a walk/run cycle to an **exact pixel height** (`target_h`) and **align horizontally by head center-X** (`median(hx)` in top 22% of sprite) so characters glide smoothly with zero horizontal jitter.
- Apply `night_grade(im, r=0.89, g=0.94, b=1.05)` so bright sprites blend naturally into moonlit horror environments.

### Step 5 — Hindi Voiceover & Rhubarb Lip-Sync (`assets/audio/` + `assets/rhubarb/`)
- Lock consistent character voices (e.g., `Charon` = Narrator, `Puck` = Vikram, `Kore` = Meera, `Aoede` = Maya/Dayan, `Orus` = Sadhu/Kaka).
- Run **Rhubarb Lip Sync v1.14.0** with phonetic recognizer:
  ```bash
  rhubarb -f json -r phonetic -o assets/rhubarb/line.json assets/audio/line.wav
  ```
- Measure exact pixel `[cx, cy, rx, ry]` of each speaking character's eyes & mouth on a 20px coordinate grid and store in `assets/char_rig_meta.json`.
- Set `"fang_mouth": true` for monsters/demons so `render_dialogue_character()` drops their **entire lower jaw + lower fangs** instead of drawing human lips over teeth.

### Step 6 — Procedural Horror SFX & Broadcast Audio Mastering
Never ship silent or flat-noise video. Layer these synchronized SFX tracks inside `build_master_soundtrack()`:
- Bandpass-filtered storm rain bed (`300–3400 Hz`) + minor-2nd/tritone sub-drone (`73.4 Hz + 77.8 Hz + 110 Hz`).
- Vehicle engine thump (`7–24 Hz` harmonics) dynamically tied to vehicle speed + sputter on stall.
- Bandpass footsteps synced to character walk/run cadence.
- Low-passed heavy boom (`180–240 Hz`) for door slams & lightning-synced thunderclaps.
- Dissonant violin horror sting (`370 + 392 + 523.3 Hz`) on monster reveals.
- Pounding heartbeat (`lub-dub`) during chases + chirp bubbles (`130 -> 380 Hz`) during quicksand scenes.
- Master final mix with FFmpeg: `highpass=f=45,loudnorm=I=-16:TP=-1.5:LRA=8`.

### Step 7 — Run Locally or via GitHub Actions
```bash
pip install -r requirements.txt
python3 src/render_studio_60s.py --smoke-test
python3 src/render_studio_60s.py --output output/kalighat_studio_60s.mp4
```
Or push this folder to GitHub and trigger **Actions -> Render Kalighat Studio 2D Horror Episode (100% CPU)**.

---

## 3. Top 10 Mistakes to NEVER Repeat
1. **NEVER** cut a character into floating parts with Pillow polygon legs — always use cohesive 6-frame sprite sheets.
2. **NEVER** reuse a standing static sprite for walking, running, or sinking in quicksand.
3. **NEVER** crop motorcycle wheels at the bottom of a sprite; keep both round wheels intact and spin them.
4. **NEVER** ask an image generator for "yellow lantern glow" on white backgrounds — prompt "unlit brass lantern, NO glow halo" and add warm flickering glow procedurally.
5. **NEVER** apply skin-cover ellipses without clipping strictly to `orig_alpha > 0.75` (prevents cheek bleed onto background).
6. **NEVER** hardcode skin RGB when `sample_skin()` can read the exact median cheek color directly from the sprite.
7. **NEVER** draw human lips over demonic fangs — use `"fang_mouth": true` for real lower-jaw drop.
8. **NEVER** reuse the same hut/location from a previous scene when the story introduces a new place.
9. **NEVER** walk characters horizontally off a curving road into bushes — use parallax scrolling or road-perspective scaling.
10. **ALWAYS** inspect a 6-frame visual QA contact sheet before rendering a full-length episode.
