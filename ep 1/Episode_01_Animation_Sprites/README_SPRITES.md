# Episode 01 — 2D Studio Animation Sprite Sheets & Sliced Transparent Cycles

Built strictly to `kalighat_studio_60s_complete_package/STUDIO_ANIMATION_PLAYBOOK.md` standards (pure `#FFFFFF` white background, zero grid lines/text/shadows/glow halos, clean alpha extraction via `clean_rgba_sheet`, height-normalized transparent PNG cycles ready for `studio_engine.py`).

## Included Sprite Sheets & Sliced Frames
- **kaka_walk**: `assets/raw_sheets/kaka_walk_sheet_raw.png` -> 5 sliced transparent PNG frames (`assets/studio_cycles/kaka_walk_0.png` .. `kaka_walk_4.png`, height=380px)
- **kaka_run**: `assets/raw_sheets/kaka_run_sheet_raw.png` -> 7 sliced transparent PNG frames (`assets/studio_cycles/kaka_run_0.png` .. `kaka_run_6.png`, height=380px)
- **kaka_comedy**: `assets/raw_sheets/kaka_govinda_comedy_sheet_raw.png` -> 3 sliced transparent PNG frames (`assets/studio_cycles/kaka_comedy_0.png` .. `kaka_comedy_2.png`, height=380px)
- **aarav_walk**: `assets/raw_sheets/aarav_walk_sheet_raw.png` -> 6 sliced transparent PNG frames (`assets/studio_cycles/aarav_walk_0.png` .. `aarav_walk_5.png`, height=260px)
- **aarav_run**: `assets/raw_sheets/aarav_run_sheet_raw.png` -> 4 sliced transparent PNG frames (`assets/studio_cycles/aarav_run_0.png` .. `aarav_run_3.png`, height=260px)
- **aarav_action**: `assets/raw_sheets/aarav_investigate_sheet_raw.png` -> 5 sliced transparent PNG frames (`assets/studio_cycles/aarav_action_0.png` .. `aarav_action_4.png`, height=260px)
- **rohit_walk**: `assets/raw_sheets/rohit_walk_sheet_raw.png` -> 6 sliced transparent PNG frames (`assets/studio_cycles/rohit_walk_0.png` .. `rohit_walk_5.png`, height=380px)
- **rohit_action**: `assets/raw_sheets/rohit_action_sheet_raw.png` -> 6 sliced transparent PNG frames (`assets/studio_cycles/rohit_action_0.png` .. `rohit_action_5.png`, height=380px)
- **priya_walk**: `assets/raw_sheets/priya_walk_sheet_raw.png` -> 6 sliced transparent PNG frames (`assets/studio_cycles/priya_walk_0.png` .. `priya_walk_5.png`, height=355px)
- **priya_action**: `assets/raw_sheets/priya_action_sheet_raw.png` -> 6 sliced transparent PNG frames (`assets/studio_cycles/priya_action_0.png` .. `priya_action_5.png`, height=355px)
- **bunty_walk**: `assets/raw_sheets/bunty_walk_sheet_raw.png` -> 6 sliced transparent PNG frames (`assets/studio_cycles/bunty_walk_0.png` .. `bunty_walk_5.png`, height=340px)
- **bunty_run**: `assets/raw_sheets/bunty_run_sheet_raw.png` -> 6 sliced transparent PNG frames (`assets/studio_cycles/bunty_run_0.png` .. `bunty_run_5.png`, height=340px)
- **bunty_comedy**: `assets/raw_sheets/bunty_comedy_scare_sheet_raw.png` -> 7 sliced transparent PNG frames (`assets/studio_cycles/bunty_comedy_0.png` .. `bunty_comedy_6.png`, height=340px)
- **pappu_walk**: `assets/raw_sheets/pappu_walk_sheet_raw.png` -> 5 sliced transparent PNG frames (`assets/studio_cycles/pappu_walk_0.png` .. `pappu_walk_4.png`, height=370px)
- **pappu_run**: `assets/raw_sheets/pappu_run_sheet_raw.png` -> 6 sliced transparent PNG frames (`assets/studio_cycles/pappu_run_0.png` .. `pappu_run_5.png`, height=370px)
- **pappu_comedy**: `assets/raw_sheets/pappu_comedy_scare_sheet_raw.png` -> 6 sliced transparent PNG frames (`assets/studio_cycles/pappu_comedy_0.png` .. `pappu_comedy_5.png`, height=370px)
- **ghost_chase**: `assets/raw_sheets/ghost_hover_chase_sheet_raw.png` -> 6 sliced transparent PNG frames (`assets/studio_cycles/ghost_chase_0.png` .. `ghost_chase_5.png`, height=440px)
- **ghost_climax**: `assets/raw_sheets/ghost_roar_and_free_sheet_raw.png` -> 7 sliced transparent PNG frames (`assets/studio_cycles/ghost_climax_0.png` .. `ghost_climax_6.png`, height=440px)
- **suv_side**: `assets/raw_sheets/suv_side_raw.png` -> transparent cropped side-profile SUV (`assets/studio_cycles/suv_side_clean.png`) with both circular wheels uncropped for `make_wheel_disc()` spinning.
