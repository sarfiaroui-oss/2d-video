# Episode 01 — Complete 160-Shot Hinglish Voice & 2D Studio Video Prompts (`EP01_VIDEO_PROMPTS_HINGLISH.md`)

> **Episode:** *raat 7 baje ke baad: kaale kuen ka raaz* (*Village After 7 PM: The Secret of the Black Well*)
> **Total Runtime:** **160 shots × 10 seconds = 26:40** (40 four-panel storyboards `BOARD_01.png`–`BOARD_40.png` / 160 individual HD shots `shots_160/SHOT_001.png`–`SHOT_160.png`)
> **Voice & Animation Balance:** **72 `NARRATOR_SHOT`** (Continuous Hinglish Narrator + Motion-Comic Camera/Weather) + **88 `ANIMATED_SHOT`** (Reusable Character Animation Folders + Hinglish Character Dialogue & 4x Rhubarb Lip-Sync)
> **Voiceover Rule (STRICT):** **100% Natural Hinglish (Hindi dialogue written cleanly in Roman/English letters)** for EVERY spoken narrator and character line. **ZERO Devanagari script & ZERO pure English voiceover!**

## Locked Hinglish TTS Voice Cast (Kalighat Studio Standard)

* **NARRATOR:** `Charon` (Warm, deep, suspenseful Hindi storyteller tone — Dark Village Toons style)

* **GOVIND KAKA:** `Orus` (Lively, upbeat, fearless Govinda-style elderly uncle energy)

* **ROHIT:** `Puck` (Grounded, clear mid-30s father voice)

* **PRIYA:** `Kore` (Warm, caring, steady mother voice)

* **AARAV:** `Leda` (Bright, curious 10-year-old boy energy)

* **BUNTY:** `Fenrir` (Expressive, jumpy, comedic panicked friend)

* **PAPPU:** `Zephyr` (High-energy, nervous, funny sidekick)

* **GHOST (KAALA KUAN PRET):** `Charon` with deep pitch-shift + cavern reverb + `"Fang_mouth": true` full lower-jaw drop

## Global Rendering Guardrails for Neon (`studio_engine.py`)

* **For `[NARRATOR_SHOT]`:** Render directly from `shots_160/SHOT_XXX.png` (1280×720) with smooth Ken Burns zoom/pan + procedural rain/mist/lantern glow overlays. Do NOT generate new sprite sheets.

* **For `[ANIMATED_SHOT]`:** Reuse the pre-sliced transparent PNG cycles inside `characters_animations/<CHARACTER>/<ANIM_TYPE>/` + `talking_closeup/` for 4x Rhubarb lip-sync. Never drop visible characters mid-scene, keep W01 outfits locked, and master final Hindi audio with `highpass=f=45,loudnorm=I=-16:TP=-1.5:LRA=8`.

## SHOT_001 | 00:00:00–00:00:10 | \[NARRATOR_SHOT\] | Subah ki packing aur safar ki shuruaat

**Visible Cast:** ROHIT, PRIYA, AARAV | **Off-Screen Voices:** NONE | **Location:** CITY_HOME_LIVING | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_001.png` (`BOARD_01.png`, panel 1)
**Animation / Camera Spec:** Slow Ken Burns zoom-in on shots_160/SHOT_001.png; warm morning sunlight glow.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Subah ki sunahari dhoop kamre mein phaili thi. Rohit apne bhaari bag ki zip band kar raha tha, Priya saman ki list mila rahi thi, aur das saal ka Aarav bade utsah se apni torch chalakar dekh raha tha."

## SHOT_002 | 00:00:10–00:00:20 | \[ANIMATED_SHOT\] | Darpok doston ka aagaman

**Visible Cast:** ROHIT, BUNTY, PAPPU | **Off-Screen Voices:** PRIYA | **Location:** CITY_HOME_DOOR | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_002.png` (`BOARD_01.png`, panel 2)
**Animation / Camera Spec:** characters_animations/BUNTY/walk/, characters_animations/PAPPU/walk/, characters_animations/ROHIT/talking_closeup/ + 4x Rhubarb lip-sync.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
BUNTY (0.3s–4.8s): "Bhai, pahad par bahut thand hogi, isliye mainne teen kambal aur takiya saath rakh liya hai!"
PAPPU (5.0s–9.4s): "Aur mainne surksha ke lie first-aid box aur Hanuman Chalisa ki chaar kitaben bhi rakh li hain!"

## SHOT_003 | 00:00:20–00:00:30 | \[ANIMATED_SHOT\] | Govind Kaka ki govinda-stail entri

**Visible Cast:** KAKA, AARAV, ROHIT, PRIYA | **Off-Screen Voices:** NONE | **Location:** CITY_HOME_DOOR | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_003.png` (`BOARD_01.png`, panel 3)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/govinda_comedy/, characters_animations/AARAV/investigate_action/ + snappy comic bounce.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
KAKA (0.3s–5.2s): "Oye hiro log! Kya baat hai, sab taiyar ho gaye? Chalo aaj pahadon ki sair par nikalate hain!"
AARAV (5.4s–9.2s): "Yeh! Kaka aa gaye! Ab asli maza aaega!"

## SHOT_004 | 00:00:30–00:00:40 | \[ANIMATED_SHOT\] | Kaka ka mashahoor daylog aur naksha

**Visible Cast:** KAKA, AARAV, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** CITY_HOME_LIVING | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_004.png` (`BOARD_01.png`, panel 4)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/talking_closeup/, characters_animations/BUNTY/talking_closeup/ + 4x Rhubarb lip-sync.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
BUNTY (0.3s–4.2s): "Kaka, yeh Kaligarh gaon surkshit toh hai naa? Wahan koi khatara toh nahin?"
KAKA (4.5s–9.5s): "Arre daro mat! Main toh bhoot ka bhi mood bana deta hoon! Umra par mat jaao, himmat par jaao!"

## SHOT_005 | 00:00:40–00:00:50 | \[NARRATOR_SHOT\] | Gaadi mein saman ki ladaee

**Visible Cast:** KAKA, ROHIT, PRIYA, AARAV, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** CITY_STREET_OUTSIDE | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_005.png` (`BOARD_02.png`, panel 1)
**Animation / Camera Spec:** Slow horizontal pan on shots_160/SHOT_005.png; bright morning sky.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Kuch hi der mein poora parivar ghar ke bahar khadi nili gaadi mein saman bandhane laga. Pappu Bunty ke bhaari suitcase ko uthate-uthate pasine se tar ho gaya, lekin sabake chehron par safar ki khushi saaf jhalak rahi thi."

## SHOT_006 | 00:00:50–00:01:00 | \[ANIMATED_SHOT\] | Safar ki shuruaat aur Kaka ka josh

**Visible Cast:** KAKA, ROHIT, PRIYA, AARAV | **Off-Screen Voices:** BUNTY, PAPPU | **Location:** SUV_INTERIOR | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_006.png` (`BOARD_02.png`, panel 2)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/talking_closeup/, characters_animations/ROHIT/talking_closeup/ + gentle road bump.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
KAKA (0.3s–4.8s): "Rohit beta, gaadi badhao! Pahadon ki thandi hawa hamein bula rahi hai!"
AARAV (5.0s–9.2s): "Paapa, thoda tez chalao! Mujhe jaldi se woh purana gaon dekhna hai!"

## SHOT_007 | 00:01:00–00:01:10 | \[NARRATOR_SHOT\] | Pahadi ghumavdar raaste

**Visible Cast:** NONE | **Off-Screen Voices:** NONE | **Location:** MOUNTAIN_ROAD_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_007.png` (`BOARD_02.png`, panel 3)
**Animation / Camera Spec:** Reusable SUV sprite (characters_animations/VEHICLES/suv_side/) with spinning wheels on scrolling Himalayan parallax OR Ken Burns pan on shots_160/SHOT_007.png.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Shahar ke shor-sharabe se door unki gaadi ab hare-bhare oonche pahadon ke ghumavdar raaston par chadhane lagi. Chaaron taraf devdar ke oonche ped aur halki safed dhundh is safar ko behad khoobsoorat bana rahi thi."

## SHOT_008 | 00:01:10–00:01:20 | \[ANIMATED_SHOT\] | Pichhli seat par samosa comedy

**Visible Cast:** BUNTY, PAPPU, AARAV | **Off-Screen Voices:** KAKA, ROHIT | **Location:** SUV_INTERIOR_BACK | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_008.png` (`BOARD_02.png`, panel 4)
**Animation / Camera Spec:** characters_animations/BUNTY/comedy_scare/, characters_animations/PAPPU/comedy_scare/ + snappy car-sway shake.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
BUNTY (0.3s–4.9s): "Rohit bhai, aaram se modo! Mera pet toh jhoole ki tarah ghoom raha hai! Arre mera samosa ud gaya!"
PAPPU (5.1s–9.4s): "Agar bhoot se pehle chakkar aa gaya, toh hamein kaun bachaega bhai!"

## SHOT_009 | 00:01:20–00:01:30 | \[NARRATOR_SHOT\] | Pahadi dhabe par chai ka padav

**Visible Cast:** KAKA, ROHIT, PRIYA, AARAV, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** HIGHWAY_DHABA | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_009.png` (`BOARD_03.png`, panel 1)
**Animation / Camera Spec:** Slow zoom-in on shots_160/SHOT_009.png; warm golden afternoon light + rising tea steam.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Shaam dhalane se thik pehle sab log pahadi mod par bane ek chhote se lakdi ke dhabe par ruke. Garama-garam kulhad ki chai ki chuskiyon ke bich Kaka ne dhabe waale boodhe chacha se Kaligarh ka raasta poochha."

## SHOT_010 | 00:01:30–00:01:40 | \[ANIMATED_SHOT\] | Chai waale chacha ki pehli chetavni

**Visible Cast:** KAKA, ROHIT, AARAV | **Off-Screen Voices:** NONE | **Location:** HIGHWAY_DHABA | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_010.png` (`BOARD_03.png`, panel 2)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/talking_closeup/, characters_animations/AARAV/investigate_action/ + tense audio drone.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
TEA_SELLER (0.3s–6.5s): "Baaboo, Kaligarh jaa rahe ho? Shaam saat baje se pehle wahan pahunch jaana aur ghar ka darwaza kasakar band kar lena!"
AARAV (6.8s–9.4s): "Saat baje ke baad wahan kya hota hai dadaji?"

## SHOT_011 | 00:01:40–00:01:50 | \[ANIMATED_SHOT\] | Bunty aur Pappu ki haalat kharab

**Visible Cast:** BUNTY, PAPPU, KAKA | **Off-Screen Voices:** NONE | **Location:** HIGHWAY_DHABA | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_011.png` (`BOARD_03.png`, panel 3)
**Animation / Camera Spec:** characters_animations/BUNTY/comedy_scare/, characters_animations/PAPPU/comedy_scare/, characters_animations/GOVIND_KAKA/govinda_comedy/.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
BUNTY (0.3s–4.6s): "Ka-ka-kya?! Saat baje ke baad bahar nahin nikalana?! Mera toh chai ka kulhad hi chhoot gaya!"
KAKA (4.9s–9.5s): "Arre chalo bhi! Khud apni aankhon se dekh lenge, dar ke aage hi toh asli maza hai!"

## SHOT_012 | 00:01:50–00:02:00 | \[NARRATOR_SHOT\] | Ghane kohre waale jungle mein pravesh

**Visible Cast:** NONE | **Off-Screen Voices:** NONE | **Location:** FOREST_ROAD_DUSK | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_012.png` (`BOARD_03.png`, panel 4)
**Animation / Camera Spec:** Slow zoom-in on shots_160/SHOT_012.png; drifting blue-grey dusk fog + procedural SUV headlight cones.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Sooraj pahadiyon ke peeche doobne laga tha. Jaise hi unki gaadi ghane jungle ke raaste par aage badhi, chaaron taraf neela aur thanda kohra chhaa gaya. Hedlait ki roshni ke saamne achanak ek purana patthar ka darwaza dikhaee diya — Kaligarh."

## SHOT_013 | 00:02:00–00:02:10 | \[NARRATOR_SHOT\] | Kaligarh ka purana board aur kauve

**Visible Cast:** AARAV, KAKA | **Off-Screen Voices:** ROHIT | **Location:** SUV_INTERIOR | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_013.png` (`BOARD_04.png`, panel 1)
**Animation / Camera Spec:** Slow pan on shots_160/SHOT_013.png; fluttering crow silhouettes + eerie wind SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Kaaee se dhake us purane board ko dekhakar Aarav khidki se chipak gaya. Usi pal ped ki sookhi daal se kaale kauvon ka jhund kaanv-kaanv karata huaa dhundhale aasman mein ud gaya."

## SHOT_014 | 00:02:10–00:02:20 | \[NARRATOR_SHOT\] | Shaam paune chhah baje gaon ka sannaata

**Visible Cast:** NONE | **Off-Screen Voices:** NONE | **Location:** VILLAGE_LANE_DUSK | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_014.png` (`BOARD_04.png`, panel 2)
**Animation / Camera Spec:** Slow tracking pan on shots_160/SHOT_014.png; cooling Kalighat twilight-blue palette.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Gaon ki patharili galiyon mein ajib saa sannaata pasara tha. Abhi shaam ke paune chhah hi baje the, lekin gaon ke log apne bachchon ka haath pakadakar tezi se gharon ke andar bhaag rahe the."

## SHOT_015 | 00:02:20–00:02:30 | \[ANIMATED_SHOT\] | Lakdi ki khidki ki tez dhamaka aawaz

**Visible Cast:** AARAV, PRIYA, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** SUV_INTERIOR | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_015.png` (`BOARD_04.png`, panel 3)
**Animation / Camera Spec:** characters_animations/PAPPU/comedy_scare/, characters_animations/PRIYA/talking_closeup/ + sudden window-slam SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
PAPPU (0.4s–4.8s): "Maan! Abhi mera dil bahar aa gaya tha! Yeh aadmi itni zor se khidki kyon patak raha hai?!"
PRIYA (5.1s–9.4s): "Pata nahin Rohit, is gaon ke log itne dare hue kyon lag rahe hain."

## SHOT_016 | 00:02:30–00:02:40 | \[NARRATOR_SHOT\] | Kaale kuen ki pehli jhalak

**Visible Cast:** AARAV, KAKA | **Off-Screen Voices:** NONE | **Location:** VILLAGE_SQUARE_DUSK | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_016.png` (`BOARD_04.png`, panel 4)
**Animation / Camera Spec:** Slow dramatic zoom-in on shots_160/SHOT_016.png; curling ground mist around the Banyan tree and Black Well.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Gaon ke chauk par ek vishal aur mude hue bargad ke ped ke neeche ek behad purana patthar ka kuan bana tha. Uske chaaron taraf laal kapada bandha tha aur bhitar se halki-halki thandi dhundh oopar uth rahi thi."

## SHOT_017 | 00:02:40–00:02:50 | \[NARRATOR_SHOT\] | Purani pahadi dharamshala par pahunchana

**Visible Cast:** KAKA, ROHIT, PRIYA, AARAV, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_EXTERIOR | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_017.png` (`BOARD_05.png`, panel 1)
**Animation / Camera Spec:** Slow zoom-in on shots_160/SHOT_017.png; flickering warm veranda lantern glow.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Gaadi ek purani lakdi aur patthar ki pahadi dharamshala ke aangan mein aakar ruki. Shaam ke chhah baj chuke the. Tabhi oopar baramde se ek buzurg aadmi laltain lie tezi se neeche utra."

## SHOT_018 | 00:02:50–00:03:00 | \[ANIMATED_SHOT\] | Gaon ke Sarpanch se mulaqaat

**Visible Cast:** KAKA, ROHIT, SARPANCH | **Off-Screen Voices:** PRIYA | **Location:** GUESTHOUSE_VERANDA | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_018.png` (`BOARD_05.png`, panel 2)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/talking_closeup/, characters_animations/ROHIT/talking_closeup/ + 4x Rhubarb lip-sync.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
SARPANCH (0.3s–5.4s): "Namaste mehmanon! Main is gaon ka Sarpanch hoon. Shukra hai aap log thik waqt par aa gaye, ab bas paintalis minute bache hain!"
KAKA (5.7s–9.4s): "Namaste Sarpanch ji! Lekin kis baat ke paintalis minute?"

## SHOT_019 | 00:03:00–00:03:10 | \[NARRATOR_SHOT\] | Sarpanch ki peetal ki ghadi — sawa chhah baje

**Visible Cast:** SARPANCH, KAKA, AARAV | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_VERANDA | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_019.png` (`BOARD_05.png`, panel 3)
**Animation / Camera Spec:** Slow zoom-in on shots_160/SHOT_019.png; loud rhythmic pocket-watch ticking SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Sarpanch ne kampate haathon se apni purani peetal ki jeb ghadi kholi. Usmen sawa chhah baj rahe the. Das saal ke Aarav ki tez aankhen turant samajh gaeen ki saat baje ka koi bada raaz is gaon mein chhupa hai."

## SHOT_020 | 00:03:10–00:03:20 | \[ANIMATED_SHOT\] | Kaale kuen ke shaap ki kahani

**Visible Cast:** SARPANCH, KAKA, ROHIT, PRIYA, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_VERANDA | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_020.png` (`BOARD_05.png`, panel 4)
**Animation / Camera Spec:** characters_animations/BUNTY/comedy_scare/, characters_animations/PAPPU/comedy_scare/, characters_animations/GOVIND_KAKA/talking_closeup/.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
SARPANCH (0.2s–6.4s): "Shaam saat baje ke baad kaale kuen se laal aankhon waala ek bhayanak saaya nikalata hai! Jo bahar mil jaae, woh kabhi vaapas nahin lautta!"
KAKA (6.7s–9.5s): "Achha? Toh aaj saat baje ka sho bada dilachaspa hone waala hai!"

## SHOT_021 | 00:03:20–00:03:30 | \[NARRATOR_SHOT\] | Lakdi ke hol mein saman rakhana

**Visible Cast:** ROHIT, PRIYA, AARAV, KAKA | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_HALL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_021.png` (`BOARD_06.png`, panel 1)
**Animation / Camera Spec:** Slow pan across shots_160/SHOT_021.png; warm yellow bulb lighting, wall clock 6:25 PM.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Dharamshala ke bade lakdi ke hol mein deewar ghadi saadhe chhah ki taraf badh rahi thi. Priya pine ka paani mez par saja rahi thi, Rohit bag oopar rakh raha tha aur Aarav balcony ki or khincha chala gaya."

## SHOT_022 | 00:03:30–00:03:40 | \[ANIMATED_SHOT\] | Bunty aur Pappu ka darwaza kila

**Visible Cast:** BUNTY, PAPPU, KAKA | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_HALL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_022.png` (`BOARD_06.png`, panel 2)
**Animation / Camera Spec:** characters_animations/BUNTY/comedy_scare/, characters_animations/PAPPU/comedy_scare/, characters_animations/GOVIND_KAKA/govinda_comedy/.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
KAKA (0.3s–4.8s): "Arre Bunty-Pappu, darwaze par yeh suitcase aur lahsun ka kila kyon bana rahe ho? Bhoot khidki se aa gaya toh?"
BUNTY (5.0s–9.4s): "Kaka, please shubh-shubh bolo! Meri pehle hi haalat patali ho rahi hai!"

## SHOT_023 | 00:03:40–00:03:50 | \[ANIMATED_SHOT\] | Balcony se Aarav ki jasoosi

**Visible Cast:** AARAV, KAKA | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_BALCONY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_023.png` (`BOARD_06.png`, panel 3)
**Animation / Camera Spec:** characters_animations/AARAV/investigate_action/, characters_animations/GOVIND_KAKA/talking_closeup/ + misty breeze.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
AARAV (0.3s–5.2s): "Kaka, dekho! Us kaale kuen ke patthar par koi ajib saa purana nishaan khuda huaa hai, main ise apni copy mein bana raha hoon!"
KAKA (5.5s–9.5s): "Vaah mere sher! Teri nazar toh bilkul baaz jaisi tez hai!"

## SHOT_024 | 00:03:50–00:04:00 | \[NARRATOR_SHOT\] | Bargad ki jadon mein chamakati chiz

**Visible Cast:** AARAV | **Off-Screen Voices:** KAKA | **Location:** WELL_DISTANT_VIEW | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_024.png` (`BOARD_06.png`, panel 4)
**Animation / Camera Spec:** Slow zoom-in on shots_160/SHOT_024.png; twinkling glint effect among twisted roots in blue dusk mist.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Tabhi shaam ki aakhiri dhundhali roshni mein bargad ki gili jadon ke bich koi peetal ki chiz halki si chamaki. Aarav use dhyan se dekh hi raha tha ki ped ke peeche ek kaala saaya hila aur gaayab ho gaya."

## SHOT_025 | 00:04:00–00:04:10 | \[ANIMATED_SHOT\] | Priya ne sabko andar bulaya

**Visible Cast:** PRIYA, KAKA, AARAV | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_BALCONY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_025.png` (`BOARD_07.png`, panel 1)
**Animation / Camera Spec:** characters_animations/PRIYA/action/, characters_animations/GOVIND_KAKA/talking_closeup/ + howling wind SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
PRIYA (0.3s–5.4s): "Kaka aur Aarav, jaldi andar aa jaaie! Paune saat baj chuke hain aur bahar ki hawa barfa jaisi thandi ho gayi hai!"
KAKA (5.7s–9.4s): "Aae bahoo aae! Chalo Aarav, andar garama-garam khaane ki khushboo aa rahi hai!"

## SHOT_026 | 00:04:10–00:04:20 | \[NARRATOR_SHOT\] | Oopri galiyare ki purani tasveer

**Visible Cast:** AARAV, BUNTY, PAPPU | **Off-Screen Voices:** PRIYA | **Location:** GUESTHOUSE_CORRIDOR | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_026.png` (`BOARD_07.png`, panel 2)
**Animation / Camera Spec:** Slow creep-in on shots_160/SHOT_026.png; creaking wooden floorboard SFX + flickering bulb.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Oopar ke purane galiyare mein lakdi ke farsh har kadam par charamara rahe the. Deewar par lagi ek dhool bhari tasveer ke saamne Aarav ruk gaya, jabaki Bunty aur Pappu har aawaz par uchhal padate the."

## SHOT_027 | 00:04:20–00:04:30 | \[NARRATOR_SHOT\] | 1986 ki khurchi huee tasveer

**Visible Cast:** AARAV, KAKA | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_CORRIDOR | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_027.png` (`BOARD_07.png`, panel 3)
**Animation / Camera Spec:** Tight zoom-in on shots_160/SHOT_027.png; flashlight beam revealing '1986' and scratched-out face.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Us purani tasveer ke kone par unnees sau chhiyasi likha tha. Hairani ki baat yeh thi ki kuen ke paas khade ek aadmi ka chehra kisi ne jaan-boojhakar khurachakar mita diya tha. Kaka gahari soch mein pad gaye."

## SHOT_028 | 00:04:30–00:04:40 | \[ANIMATED_SHOT\] | Ataari ka darwaza dhadam se band!

**Visible Cast:** BUNTY, PAPPU, KAKA, AARAV | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_CORRIDOR | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_028.png` (`BOARD_07.png`, panel 4)
**Animation / Camera Spec:** characters_animations/PAPPU/comedy_scare/, characters_animations/BUNTY/comedy_scare/ + loud door-slam boom.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
PAPPU (0.3s–4.7s): "Bachao! Chhat par koi hai! Arre Bunty, mujhe pakado, main hawa mein ud gaya!"
KAKA (5.0s–9.4s): "Hahaha! Arre woh sirfa tez hawa thi Pappu! Chalo neeche khaana thanda ho raha hai!"

## SHOT_029 | 00:04:40–00:04:50 | \[ANIMATED_SHOT\] | Sarpanch ki aakhiri chetavni

**Visible Cast:** SARPANCH, ROHIT, PRIYA | **Off-Screen Voices:** KAKA | **Location:** GUESTHOUSE_HALL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_029.png` (`BOARD_08.png`, panel 1)
**Animation / Camera Spec:** characters_animations/ROHIT/talking_closeup/, characters_animations/PRIYA/talking_closeup/ + lantern glow.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
SARPANCH (0.2s–6.5s): "Pichhle saal bhi shahar se do ladake saat baje ke baad kuen ke paas gaye the... Aadhi raat ko chikhte hue gaon chhodakar bhaag gaye! Darwaza mat kholna!"
ROHIT (6.8s–9.5s): "Ji Sarpanch ji, hum poora dhyan rakhenge."

## SHOT_030 | 00:04:50–00:05:00 | \[ANIMATED_SHOT\] | Khaane ki mez par daal comedy

**Visible Cast:** KAKA, ROHIT, PRIYA, AARAV, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_HALL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_030.png` (`BOARD_08.png`, panel 2)
**Animation / Camera Spec:** characters_animations/BUNTY/comedy_scare/, characters_animations/PAPPU/comedy_scare/ + playful splash SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
BUNTY (0.3s–4.5s): "Aah! Garam daal! Arre Pappu, tera haath itna kyon kaamp raha hai?!"
PAPPU (4.8s–9.4s): "Maaf karana bhai, bahar kuch khadaka laga toh chammach hi chhoot gaya!"

## SHOT_031 | 00:05:00–00:05:10 | \[ANIMATED_SHOT\] | Kaka ka hansane waala qissa

**Visible Cast:** KAKA, PRIYA, AARAV | **Off-Screen Voices:** ROHIT | **Location:** GUESTHOUSE_HALL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_031.png` (`BOARD_08.png`, panel 3)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/govinda_comedy/, characters_animations/PRIYA/action/ + warm laughter.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
KAKA (0.3s–6.2s): "Ek baar rajasthan ke registan mein ek bhoot mujhe darane aaya tha — mainne uske saath aisa garaba kiya ki bechara bhoot khud thakakar bhaag gaya!"
AARAV (6.5s–9.4s): "Hahaha! Kaka aap duniya ke sabase masta ankal ho!"

## SHOT_032 | 00:05:10–00:05:20 | \[NARRATOR_SHOT\] | Saat bajane mein paanch minute baaki

**Visible Cast:** ROHIT, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_HALL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_032.png` (`BOARD_08.png`, panel 4)
**Animation / Camera Spec:** Slow zoom on shots_160/SHOT_032.png; flickering bulb animation + heavy pendulum tick SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Tabhi deewar ghadi mein chhah bajakar pachapan minute hue. Bahar hawa ki gadagadahat achanak badh gayi aur kamre ka balba do baar jhilmilaya. Rohit ne sabko apni torch paas rakhane ko kaha."

## SHOT_033 | 00:05:20–00:05:30 | \[NARRATOR_SHOT\] | Sunsan gali mein kutton ka rona

**Visible Cast:** NONE | **Off-Screen Voices:** NONE | **Location:** VILLAGE_LANE_NIGHT | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_033.png` (`BOARD_09.png`, panel 1)
**Animation / Camera Spec:** Slow pan across shots_160/SHOT_033.png; drifting moonlit blue fog + distant dog howl SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Bahar chandani raat mein poora gaon nile kohre mein doob chuka tha. Sunsan gali mein kutte bargad ke ped ki taraf munh karke dar se rone lage aur har ghar ki battiyan ek-ek karke bujh gaeen."

## SHOT_034 | 00:05:30–00:05:40 | \[NARRATOR_SHOT\] | Kaale kuen se uthta kaala dhuaan

**Visible Cast:** NONE | **Off-Screen Voices:** NONE | **Location:** BLACK_WELL_NIGHT | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_034.png` (`BOARD_09.png`, panel 2)
**Animation / Camera Spec:** Slow push-in on shots_160/SHOT_034.png; rising black smoke overlay + faint metallic chain clink SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Udhar bargad ke neeche purane kaale kuen ke bhitar se gadha kaala dhuaan ubalate paani ki tarah bahar phailne laga. Andheri gaharaee se lohe ki bhaari zanjeer ghisatane ki daravni aawaz goonji."

## SHOT_035 | 00:05:40–00:05:50 | \[ANIMATED_SHOT\] | Chhah bajakar unasath minute — Kaka ka bharosa

**Visible Cast:** AARAV, KAKA | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_HALL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_035.png` (`BOARD_09.png`, panel 3)
**Animation / Camera Spec:** characters_animations/AARAV/talking_closeup/, characters_animations/GOVIND_KAKA/talking_closeup/ + heartbeat SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
AARAV (0.3s–4.4s): "Kaka, saat bajane mein bas ek minute baaki hai... Kya woh saaya sach mein aaega?"
KAKA (4.7s–9.5s): "Himmat rakh mere sher! Sach ko apni aankhon se dekhne ka waqt aa gaya hai."

## SHOT_036 | 00:05:50–00:06:00 | \[NARRATOR_SHOT\] | Mandir ke ghante par thik saat baje!

**Visible Cast:** NONE | **Off-Screen Voices:** NONE | **Location:** VILLAGE_TEMPLE_NIGHT | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_036.png` (`BOARD_09.png`, panel 4)
**Animation / Camera Spec:** Dramatic zoom on shots_160/SHOT_036.png; lightning flash + 7 deep echoing brass bell chimes.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Pahadi ke oopar purane mandir ka bhaari peetal ka ghanta tez aandhi mein khud-ba-khud hilne laga — aur thik saat baje uski goonj poori ghaati mein phail gayi."

## SHOT_037 | 00:06:00–00:06:10 | \[ANIMATED_SHOT\] | Achanak poore gaon ki bijli gul!

**Visible Cast:** KAKA, ROHIT, PRIYA, AARAV, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_HALL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_037.png` (`BOARD_10.png`, panel 1)
**Animation / Camera Spec:** characters_animations/BUNTY/comedy_scare/, characters_animations/PAPPU/comedy_scare/ + power-cut buzz + flashlight beams.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
BUNTY (0.3s–4.4s): "Aah! Bijli chali gayi! Andhera ho gaya, koi mujhe pakado!"
ROHIT (4.7s–9.4s): "Shaant raho Bunty! Kaka aur Aarav ne torch jala li hai, main laltain jala raha hoon!"

## SHOT_038 | 00:06:10–00:06:20 | \[NARRATOR_SHOT\] | Laltain ki pili roshni aur lambe saaye

**Visible Cast:** ROHIT, PRIYA, AARAV | **Off-Screen Voices:** KAKA | **Location:** GUESTHOUSE_HALL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_038.png` (`BOARD_10.png`, panel 2)
**Animation / Camera Spec:** Slow zoom on shots_160/SHOT_038.png; warm flickering procedural kerosene lantern glow.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Rohit ne mez par rakhi purani peetal ki laltain jala di. Kamara halki pili roshni se chamak utha, lekin divaron par nachte lambe sayon ne mahaul ko aur bhi rahasyamay bana diya."

## SHOT_039 | 00:06:20–00:06:30 | \[ANIMATED_SHOT\] | Aangan mein zanjeer ghisatane ki aawaz

**Visible Cast:** KAKA, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_HALL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_039.png` (`BOARD_10.png`, panel 3)
**Animation / Camera Spec:** characters_animations/PAPPU/comedy_scare/, characters_animations/GOVIND_KAKA/walk/ + scraping chain SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
PAPPU (0.3s–4.8s): "Suno... Bahar aangan mein yeh lohe ki zanjeer kiske ghisatane ki aawaz hai?!"
KAKA (5.1s–9.4s): "Ruko, main khidki se jhankakar dekhta hoon ki kaun mehman aaya hai!"

## SHOT_040 | 00:06:30–00:06:40 | \[NARRATOR_SHOT\] | Khidki ki darar se dikha kaala saaya

**Visible Cast:** KAKA, AARAV | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_WINDOW | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_040.png` (`BOARD_10.png`, panel 4)
**Animation / Camera Spec:** Tight suspense zoom on shots_160/SHOT_040.png; eerie low horror drone.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Kaka aur Aarav ne lakdi ki khidki ki patali darar se bahar jhanka. Nile kohre ke bich aangan ki deewar ke paar ek lamba, daravna saaya bilkul chupchap sarakata huaa dikhaee diya."

## SHOT_041 | 00:06:40–00:06:50 | \[ANIMATED_SHOT\] | Rasoee ke bartanon ki comedy barasat!

**Visible Cast:** BUNTY, PAPPU | **Off-Screen Voices:** PRIYA, ROHIT | **Location:** GUESTHOUSE_KITCHEN | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_041.png` (`BOARD_11.png`, panel 1)
**Animation / Camera Spec:** characters_animations/BUNTY/comedy_scare/, characters_animations/PAPPU/comedy_scare/ + clattering metal pots SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
BUNTY (0.3s–4.8s): "Bachao! Bachao! Bhoot ne mujh par hamala kar diya! Arre yeh kya gir raha hai?!"
PAPPU (5.1s–9.4s): "Arre bhoot nahin hai bhai, tumne khud rasoee ki almari gira di — yeh stil ke bartan hain!"

## SHOT_042 | 00:06:50–00:07:00 | \[ANIMATED_SHOT\] | Safed chaadar waala nakli bhoot!

**Visible Cast:** BUNTY, PAPPU, ROHIT, PRIYA | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_HALL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_042.png` (`BOARD_11.png`, panel 2)
**Animation / Camera Spec:** characters_animations/PAPPU/comedy_scare/, characters_animations/BUNTY/comedy_scare/, characters_animations/PRIYA/action/.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
BUNTY (0.3s–4.8s): "Bhoot! Pappu bhoot ban gaya! Rohit bhai, mujhe apni pith par chadha lo!"
PRIYA (5.1s–9.4s): "Hahaha, ruko bhi! Yeh koi bhoot nahin, hawa se udakar giri safed chaadar hai!"

## SHOT_043 | 00:07:00–00:07:10 | \[NARRATOR_SHOT\] | Achanak hansi tham gayi — darwaza khula!

**Visible Cast:** KAKA, ROHIT, PRIYA, AARAV, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_HALL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_043.png` (`BOARD_11.png`, panel 3)
**Animation / Camera Spec:** Sudden dramatic zoom-out on shots_160/SHOT_043.png; freezing blue fog rushing indoors + loud wind boom.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Abhi sab log chaadar waale mazak par hans hi rahe the ki achanak ek barphile jhonke se baramde ke darwaze dhadam se khul gaye. Laltain ki lau kaamp uthi aur sabake chehron se hansi gaayab ho gayi."

## SHOT_044 | 00:07:10–00:07:20 | \[NARRATOR_SHOT\] | Kohre mein jalati do laal aankhen

**Visible Cast:** GHOST_KAALA_KUAN | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_COURTYARD | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_044.png` (`BOARD_11.png`, panel 4)
**Animation / Camera Spec:** Slow chilling zoom-in on shots_160/SHOT_044.png; glowing crimson eyes + horror violin sting SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Aangan ke dhundhale darwaze ke bich gadhe kaale dhuen ke andar do angare jaisi laal aankhen dahak uthin. Is baar yeh koi chaadar yaa vaham nahin tha — kaale kuen ka asli saaya unke saamne khada tha."

## SHOT_045 | 00:07:20–00:07:30 | \[ANIMATED_SHOT\] | Kaale kuen ke pret ka bhayanak roop

**Visible Cast:** GHOST_KAALA_KUAN | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_COURTYARD | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_045.png` (`BOARD_12.png`, panel 1)
**Animation / Camera Spec:** characters_animations/KAALA_KUAN_PRET/roar_and_climax/ + full lower-jaw demonic Rhubarb lip-sync + thunder.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
GHOST (0.4s–9.2s): "Kaun mere kuen ke paas aaya hai?! Shaam saat baje ke baad... Yeh poora gaon sirfa mera hai! Koi zinda nahin bachega!"

## SHOT_046 | 00:07:30–00:07:40 | \[ANIMATED_SHOT\] | Parivar aur doston ki ghabarahat

**Visible Cast:** ROHIT, PRIYA, BUNTY, PAPPU, AARAV | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_VERANDA | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_046.png` (`BOARD_12.png`, panel 2)
**Animation / Camera Spec:** characters_animations/ROHIT/action/, characters_animations/BUNTY/comedy_scare/, characters_animations/PAPPU/comedy_scare/.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
ROHIT (0.3s–4.6s): "Sab log peeche hato! Priya, Aarav ko lekar andar chalo!"
BUNTY (4.9s–9.4s): "Meri toh tangen hi kaam nahin kar rahin! Pappu, mujhe is khambhe ke peeche chhupa le!"

## SHOT_047 | 00:07:40–00:07:50 | \[ANIMATED_SHOT\] | Nidar Govind Kaka aage badhe

**Visible Cast:** KAKA | **Off-Screen Voices:** ROHIT, PRIYA | **Location:** GUESTHOUSE_VERANDA | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_047.png` (`BOARD_12.png`, panel 3)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/walk/, characters_animations/GOVIND_KAKA/govinda_comedy/ + heroic upbeat chord.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
PRIYA (0.3s–4.2s): "Kaka, rukie! Bahar mat jaaie, woh bahut khatarnak hai!"
KAKA (4.5s–9.5s): "Arre ruko bahoo, hamare svagat mein mehman aae hain — bina mile thodi jaane doonga!"

## SHOT_048 | 00:07:50–00:08:00 | \[ANIMATED_SHOT\] | Kaka ka govinda-stail selphi mazak!

**Visible Cast:** KAKA, GHOST_KAALA_KUAN | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_COURTYARD | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_048.png` (`BOARD_12.png`, panel 4)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/govinda_comedy/, characters_animations/KAALA_KUAN_PRET/roar_and_climax/ + comic record-scratch SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
KAKA (0.3s–6.5s): "Oye andhere ke suparastar! Zara meri torch ki roshni mein toh aa, tere saath ek badhiya selphi leni hai!"
GHOST (6.8s–9.4s): "Hain?! Too... Too mujhse dar kyon nahin raha?!"

## SHOT_049 | 00:08:00–00:08:10 | \[ANIMATED_SHOT\] | Bunty-Pappu hairan, Aarav khush!

**Visible Cast:** BUNTY, PAPPU, AARAV | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_VERANDA | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_049.png` (`BOARD_13.png`, panel 1)
**Animation / Camera Spec:** characters_animations/PAPPU/talking_closeup/, characters_animations/AARAV/investigate_action/ + snappy reaction.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
PAPPU (0.3s–4.8s): "Bunty, dekh raha hai?! Kaka asli bhoot ke saath selphi le rahe hain!"
AARAV (5.1s–9.4s): "Vaah Kaka! Aap duniya ke sabase nidar hiro ho!"

## SHOT_050 | 00:08:10–00:08:20 | \[ANIMATED_SHOT\] | Pret ka gusse mein hamala aur Kaka ki phurti

**Visible Cast:** GHOST_KAALA_KUAN, KAKA | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_COURTYARD | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_050.png` (`BOARD_13.png`, panel 2)
**Animation / Camera Spec:** characters_animations/KAALA_KUAN_PRET/hover_chase/, characters_animations/GOVIND_KAKA/run/ + bright torch flash.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
GHOST (0.3s–4.6s): "Mera mazak udata hai?! Le, is kaale dhuen ka samna kar!"
KAKA (4.9s–9.4s): "Arre vaah, tez hai bhai! Par meri torch ki chamak ke aage tera andhera nahin tikega!"

## SHOT_051 | 00:08:20–00:08:30 | \[NARRATOR_SHOT\] | Aarav ki nazar padi lohe ki zanjeer par

**Visible Cast:** AARAV, GHOST_KAALA_KUAN | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_VERANDA | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_051.png` (`BOARD_13.png`, panel 3)
**Animation / Camera Spec:** Tight zoom-in on shots_160/SHOT_051.png; spotlight circle on rusted iron wrist shackle.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Jaise hi Kaka ki tez torch pret par padi, Aarav ki tez nazaron ne ek anokhi chiz dekh li. Us pret ke baaen haath mein jang lagi huee ek bhaari lohe ki tooti zanjeer bandhi thi — jaise kisi ne use qaid kiya ho."

## SHOT_052 | 00:08:30–00:08:40 | \[NARRATOR_SHOT\] | Dhuen mein ghulakar pret ka gaayab hona

**Visible Cast:** GHOST_KAALA_KUAN, KAKA | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_COURTYARD | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_052.png` (`BOARD_13.png`, panel 4)
**Animation / Camera Spec:** Slow zoom-out on shots_160/SHOT_052.png; swirling black smoke vanishing toward the Banyan tree.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Tez roshni se ghabarakar woh pret ek bhayanak chikh ke saath kaale dhuen mein badal gaya aur tezi se bargad ke ped ki taraf udakar gaayab ho gaya. Kaka gahari soch mein doobe use jaate dekhte rahe."

## SHOT_053 | 00:08:40–00:08:50 | \[ANIMATED_SHOT\] | Hol mein vaapas lautakar charcha

**Visible Cast:** KAKA, ROHIT, PRIYA, AARAV, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_HALL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_053.png` (`BOARD_14.png`, panel 1)
**Animation / Camera Spec:** characters_animations/ROHIT/talking_closeup/, characters_animations/PRIYA/talking_closeup/ + warm lantern glow.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
ROHIT (0.3s–5.2s): "Kaka, yeh sachamuch janleva tha! Kal subah hote hi hum sab vaapas shahar laut chalenge."
PRIYA (5.5s–9.4s): "Pehle sab log aaram se baith jaaie, main garama-garam adarak ki chai banati hoon."

## SHOT_054 | 00:08:50–00:09:00 | \[NARRATOR_SHOT\] | Priya ki adarak waali chai se mili raahat

**Visible Cast:** PRIYA, ROHIT, AARAV | **Off-Screen Voices:** KAKA | **Location:** GUESTHOUSE_HALL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_054.png` (`BOARD_14.png`, panel 2)
**Animation / Camera Spec:** Slow warm pan on shots_160/SHOT_054.png; gentle steam rising from cups.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Priya ne sabko garama-garam chai ke gilas thamae. Thandi aur daravni raat mein us garam chai aur Priya ki shaant muskan ne sabake ghabarae hue dilon ko thoda sambhal liya."

## SHOT_055 | 00:09:00–00:09:10 | \[ANIMATED_SHOT\] | Kambal ke neeche Bunty-Pappu ki packing!

**Visible Cast:** BUNTY, PAPPU, KAKA | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_HALL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_055.png` (`BOARD_14.png`, panel 3)
**Animation / Camera Spec:** characters_animations/BUNTY/comedy_scare/, characters_animations/PAPPU/comedy_scare/, characters_animations/GOVIND_KAKA/govinda_comedy/.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
BUNTY (0.3s–4.8s): "Main toh abhi paidal hi shahar bhagne ko taiyar hoon! Mera bag paik ho gaya!"
KAKA (5.1s–9.5s): "Hahaha! Pehle chai toh khatma kar lo bahaduron! Khaali pet bhagoge toh thak jaoge!"

## SHOT_056 | 00:09:10–00:09:20 | \[ANIMATED_SHOT\] | Aarav ne dikhaya zanjeer waala surag

**Visible Cast:** AARAV, KAKA, ROHIT, PRIYA | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_HALL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_056.png` (`BOARD_14.png`, panel 4)
**Animation / Camera Spec:** characters_animations/AARAV/investigate_action/, characters_animations/GOVIND_KAKA/talking_closeup/.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
AARAV (0.3s–6.2s): "Kaka, mainne uski kalaee par tooti huee lohe ki zanjeer dekhi! Woh sirfa darane nahin aaya tha — uske saath koi bada anyay huaa hai!"
KAKA (6.5s–9.5s): "Bilkul sahi pakada mere chhote jasoos!"

## SHOT_057 | 00:09:20–00:09:30 | \[ANIMATED_SHOT\] | Kaka ka himmat badhane waala sandesh

**Visible Cast:** KAKA, AARAV, ROHIT, PRIYA, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_HALL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_057.png` (`BOARD_15.png`, panel 1)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/govinda_comedy/ (hand-over-heart pose) + inspiring warm music.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
KAKA (0.2s–9.4s): "Dekho bachchon, dar hamein tab tak hi darata hai jab tak hum usse bhagte hain! Agar hum kal subah is raaz ki sachchai dhoondh len, toh is bechare gaon ka dar hamesha ke lie khatma ho jaega!"

## SHOT_058 | 00:09:30–00:09:40 | \[ANIMATED_SHOT\] | Rohit ne ek din rukne ki haami bhari

**Visible Cast:** ROHIT, PRIYA, KAKA | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_HALL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_058.png` (`BOARD_15.png`, panel 2)
**Animation / Camera Spec:** characters_animations/ROHIT/talking_closeup/, characters_animations/PRIYA/talking_closeup/.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
ROHIT (0.3s–5.2s): "Thik hai Kaka, hum kal ek din aur rukenge — lekin sab saath rahenge aur koi khatara mol nahin lenge."
PRIYA (5.5s–9.4s): "Haan, din ke ujale mein hum sab milakar sachchai ka pata laga sakate hain."

## SHOT_059 | 00:09:40–00:09:50 | \[NARRATOR_SHOT\] | Hol mein sabaki anokhi nind

**Visible Cast:** KAKA, ROHIT, PRIYA, AARAV, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_HALL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_059.png` (`BOARD_15.png`, panel 3)
**Animation / Camera Spec:** Slow pan on shots_160/SHOT_059.png; soft blue moonlight + gentle comic snoring SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Raat gahara gayi. Hol mein gadde bichhae gaye. Bunty aur Pappu poori raat torch ko talavar ki tarah pakadakar jagte rahe, jabaki nidar Govind Kaka maathe par chashma lagae maze se kharrate bharate so gaye."

## SHOT_060 | 00:09:50–00:10:00 | \[NARRATOR_SHOT\] | Aadhi raat ko kuen par udas pret

**Visible Cast:** GHOST_KAALA_KUAN | **Off-Screen Voices:** NONE | **Location:** BLACK_WELL_NIGHT | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_060.png` (`BOARD_15.png`, panel 4)
**Animation / Camera Spec:** Slow melancholic zoom-in on shots_160/SHOT_060.png; soft mournful wind SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Udhar aadhi raat ke sannate mein woh bhayanak pret kaale kuen ki munder par akela baitha tha. Apni zanjeer waali kalaee ko dekhakar woh bahut udas lag raha tha — maano barason se kisi madad ka intazar kar raha ho."

## SHOT_061 | 00:10:00–00:10:10 | \[NARRATOR_SHOT\] | Kaligarh ki sunahari subah

**Visible Cast:** NONE | **Off-Screen Voices:** NONE | **Location:** VILLAGE_SQUARE_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_061.png` (`BOARD_16.png`, panel 1)
**Animation / Camera Spec:** Sweeping bright pan across shots_160/SHOT_061.png; morning birdsong SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Raat ka kaala kohra chhant gaya aur pahadiyon ke oopar se sunahara sooraj nikal aaya. Chidiyon ki chahachahahat ke saath gaon ke log phir se apne gharon ke darwaze kholne lage."

## SHOT_062 | 00:10:10–00:10:20 | \[ANIMATED_SHOT\] | Kaka ka subah waala govinda yoga!

**Visible Cast:** KAKA, AARAV, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_COURTYARD | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_062.png` (`BOARD_16.png`, panel 2)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/govinda_comedy/, characters_animations/BUNTY/comedy_scare/, characters_animations/PAPPU/comedy_scare/.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
KAKA (0.3s–5.4s): "Chalo bhaeeyon, subah ki kasarat karo! Umra par mat jaao, himmat aur phurti par jaao!"
BUNTY (5.7s–9.4s): "Uf! Kaka, meri kamar toh kal raat ke dar se hi akad gayi hai!"

## SHOT_063 | 00:10:20–00:10:30 | \[NARRATOR_SHOT\] | Subah aath baje jasoosi mishan shuroo

**Visible Cast:** ROHIT, PRIYA, KAKA, AARAV | **Off-Screen Voices:** BUNTY, PAPPU | **Location:** GUESTHOUSE_COURTYARD | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_063.png` (`BOARD_16.png`, panel 3)
**Animation / Camera Spec:** Slow pan on shots_160/SHOT_063.png; bright crisp daylight.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Subah sawa aath baje Priya ne sabko paani aur seb die. Rohit ne apni ghadi dekhi aur poora parivar donon doston ke saath din ke ujale mein us rahasyamayi kaale kuen ki or chal pada."

## SHOT_064 | 00:10:30–00:10:40 | \[NARRATOR_SHOT\] | Din ke ujale mein kaala kuan

**Visible Cast:** KAKA, ROHIT, PRIYA, AARAV, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** BLACK_WELL_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_064.png` (`BOARD_16.png`, panel 4)
**Animation / Camera Spec:** Slow zoom-in on shots_160/SHOT_064.png; dappled sunlight through Banyan leaves.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Vishal bargad ke neeche woh purana kaala kuan din ki roshni mein behad viran aur soona dikhaee de raha tha. Aarav turant uske paas jaa baitha, jabaki Bunty aur Pappu paanch kadam peeche hi ruke rahe."

## SHOT_065 | 00:10:40–00:10:50 | \[ANIMATED_SHOT\] | Patthar par khude sooraj aur zanjeer ke nishaan

**Visible Cast:** AARAV, KAKA | **Off-Screen Voices:** ROHIT | **Location:** BLACK_WELL_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_065.png` (`BOARD_17.png`, panel 1)
**Animation / Camera Spec:** characters_animations/AARAV/investigate_action/, characters_animations/GOVIND_KAKA/talking_closeup/.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
AARAV (0.3s–5.4s): "Kaka, yahan dekhie! Patthar par sooraj aur zanjeer ka nishaan bana hai aur ek tir neeche ki taraf ishara kar raha hai!"
KAKA (5.7s–9.4s): "Zara neeche jhankakar dekhte hain ki is kuen mein kya chhupa hai."

## SHOT_066 | 00:10:50–00:11:00 | \[ANIMATED_SHOT\] | Sookhe kuen ke andar gupta surang!

**Visible Cast:** KAKA, ROHIT, AARAV | **Off-Screen Voices:** NONE | **Location:** BLACK_WELL_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_066.png` (`BOARD_17.png`, panel 2)
**Animation / Camera Spec:** characters_animations/ROHIT/talking_closeup/, characters_animations/AARAV/talking_closeup/ + echoing breeze SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
ROHIT (0.3s–5.4s): "Arre, yeh kuan toh barason se sookha pada hai — aur pandrah phut neeche deewar mein ek purani gupta surang bani huee hai!"
KAKA (5.7s–9.4s): "Matalab asli raaz usi surang ke andar chhupa hai!"

## SHOT_067 | 00:11:00–00:11:10 | \[ANIMATED_SHOT\] | Chhipakali se dara Bunty — mil gaya surag!

**Visible Cast:** BUNTY, PAPPU, AARAV | **Off-Screen Voices:** NONE | **Location:** BLACK_WELL_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_067.png` (`BOARD_17.png`, panel 3)
**Animation / Camera Spec:** characters_animations/BUNTY/comedy_scare/, characters_animations/AARAV/investigate_action/ + comic boing SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
BUNTY (0.3s–4.6s): "Aah! Chhipakali! Bhoot ki chhipakali! Bachao!"
AARAV (4.9s–9.4s): "Ruko Bunty ankal! Aapke pair se mitti hati hai — wahan zamin mein kuch chamak raha hai!"

## SHOT_068 | 00:11:10–00:11:20 | \[NARRATOR_SHOT\] | Mitti mein daba purana peetal ka loket

**Visible Cast:** AARAV, KAKA, PRIYA | **Off-Screen Voices:** NONE | **Location:** BLACK_WELL_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_068.png` (`BOARD_17.png`, panel 4)
**Animation / Camera Spec:** Tight zoom-in on shots_160/SHOT_068.png; warm sunlit sparkle.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Aarav ne daudakar mitti se ek purani tooti huee peetal ki loket uthaee. Jaise hi Kaka ne dhool jhadakar us loket ko khola, Priya aur Aarav ki aankhen hairani se badi ho gaeen."

## SHOT_069 | 00:11:20–00:11:30 | \[NARRATOR_SHOT\] | Loket ke andar 1986 ki tasveer

**Visible Cast:** KAKA, PRIYA, ROHIT, AARAV | **Off-Screen Voices:** NONE | **Location:** BLACK_WELL_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_069.png` (`BOARD_18.png`, panel 1)
**Animation / Camera Spec:** Extreme zoom-in on shots_160/SHOT_069.png; emotional soft flute note.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Loket ke bhitar ek hansate hue naujvan paharedar, uski patni aur ek chhoti si bachchi ki purani tasveer thi. Uske kinare par saaf akshron mein likha tha — Raghav, unnees sau chhiyasi."

## SHOT_070 | 00:11:30–00:11:40 | \[ANIMATED_SHOT\] | Chauk par Sarpanch se poochhtachh

**Visible Cast:** KAKA, ROHIT, SARPANCH | **Off-Screen Voices:** PRIYA, AARAV | **Location:** VILLAGE_SQUARE_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_070.png` (`BOARD_18.png`, panel 2)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/talking_closeup/, characters_animations/ROHIT/talking_closeup/.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
KAKA (0.3s–4.8s): "Sarpanch ji, yeh loket hamein kaale kuen ke paas mila hai. Yeh Raghav kaun the?"
SARPANCH (5.1s–9.5s): "Ya-yeh toh Raghav ka loket hai! Aap logon ko yeh kahan se mila?!"

## SHOT_071 | 00:11:40–00:11:50 | \[NARRATOR_SHOT\] | Sarpanch ki chuppi aur gaon ki daadi ka aana

**Visible Cast:** SARPANCH, KAKA, PRIYA | **Off-Screen Voices:** NONE | **Location:** VILLAGE_SQUARE_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_071.png` (`BOARD_18.png`, panel 3)
**Animation / Camera Spec:** Slow pan on shots_160/SHOT_071.png; gentle empathetic tone.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Sarpanch ne sharma aur dar se apna sir jhuka liya. Kaka ne unke kandhe par haath rakhakar sach bolne ko kaha. Tabhi paas ke ghar se ek buzurg daadi aage badhakar aaeen."

## SHOT_072 | 00:11:50–00:12:00 | \[ANIMATED_SHOT\] | Daadi ne khola chalis saal purana raaz

**Visible Cast:** DADI, KAKA, PRIYA, AARAV | **Off-Screen Voices:** ROHIT | **Location:** VILLAGE_SQUARE_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_072.png` (`BOARD_18.png`, panel 4)
**Animation / Camera Spec:** characters_animations/PRIYA/talking_closeup/, characters_animations/AARAV/talking_closeup/ + emotional transition.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
DADI (0.3s–9.4s): "Main batati hoon asli sach beta... Chalis saal pehle Raghav is gaon ka sabase eemandar paharedar tha. Gaon ki zamin aur paani ke asli kaghzat usi ki rakhavali mein rahate the."

## SHOT_073 | 00:12:00–00:12:10 | \[NARRATOR_SHOT\] | Flaishbaik 1986 — eemandar paharedar Raghav

**Visible Cast:** NONE | **Off-Screen Voices:** DADI | **Location:** FLASHBACK_VILLAGE_1986 | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_073.png` (`BOARD_19.png`, panel 1)
**Animation / Camera Spec:** Sepia-tinted slow pan on shots_160/SHOT_073.png; nostalgic vintage audio filter.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Saal unnees sau chhiyasi mein poora gaon Raghav ki eemandari ki misal deta tha. Lekin gaon ke lalchi zamindar ki buri nazar hamesha gaon ki un kimti zaminon ke kaghzat par tiki rahati thi."

## SHOT_074 | 00:12:10–00:12:20 | \[NARRATOR_SHOT\] | Flaishbaik 1986 — zamindar ki sazish

**Visible Cast:** NONE | **Off-Screen Voices:** DADI | **Location:** FLASHBACK_WELL_1986 | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_074.png` (`BOARD_19.png`, panel 2)
**Animation / Camera Spec:** Dark sepia-red zoom on shots_160/SHOT_074.png; thunder + chain clank SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Ek andheri raat zamindar aur uske gundon ne Raghav par chori ka jhootha ilzaam lagaya, asli kaghzat kuen ke gupta tahakhane mein chhupa die aur zanjeer bandhakar bechare Raghav ko kaale kuen mein dhakel diya."

## SHOT_075 | 00:12:20–00:12:30 | \[ANIMATED_SHOT\] | Anyay sunakar sabaka dil bhar aaya

**Visible Cast:** KAKA, ROHIT, PRIYA, AARAV, BUNTY, PAPPU, DADI | **Off-Screen Voices:** NONE | **Location:** VILLAGE_SQUARE_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_075.png` (`BOARD_19.png`, panel 3)
**Animation / Camera Spec:** characters_animations/PRIYA/talking_closeup/, characters_animations/ROHIT/talking_closeup/.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
PRIYA (0.3s–4.8s): "Kitna bada anyay huaa! Bechare Raghav ka parivar aaj bhi jhoothe ilzaam se badanam hai!"
ROHIT (5.1s–9.4s): "Us lalchi zamindar ne poore gaon se sach chhupakar rakha!"

## SHOT_076 | 00:12:30–00:12:40 | \[ANIMATED_SHOT\] | Aarav ka samajhadar samadhan

**Visible Cast:** AARAV, KAKA, DADI | **Off-Screen Voices:** NONE | **Location:** VILLAGE_SQUARE_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_076.png` (`BOARD_19.png`, panel 4)
**Animation / Camera Spec:** characters_animations/AARAV/investigate_action/, characters_animations/GOVIND_KAKA/talking_closeup/.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
AARAV (0.3s–6.2s): "Daadi, agar woh asli kaghzat abhi bhi kuen ki gupta surang mein hain, toh hum unhein nikalakar Raghav ankal ka naam saaf kar sakate hain!"
DADI (6.5s–9.4s): "Haan beta, tabhi unki aatma ko shanti milegi!"

## SHOT_077 | 00:12:40–00:12:50 | \[ANIMATED_SHOT\] | Kaka ne uthaya insaaf ka bida

**Visible Cast:** KAKA, ROHIT, PRIYA, AARAV | **Off-Screen Voices:** BUNTY, PAPPU | **Location:** VILLAGE_SQUARE_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_077.png` (`BOARD_20.png`, panel 1)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/govinda_comedy/ (heroic pointing stance) + energetic heroic theme.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
KAKA (0.3s–6.2s): "Toh tay ho gaya! Aaj raat hum us surang mein jaenge, asli saboot nikalenge aur Raghav bhai ko insaaf dilakar rahenge!"
AARAV (6.5s–9.4s): "Yas Kaka! Mishan kaala kuan shuroo!"

## SHOT_078 | 00:12:50–00:13:00 | \[ANIMATED_SHOT\] | 'aaj raat' sunte hi Bunty-Pappu behosh!

**Visible Cast:** BUNTY, PAPPU, KAKA | **Off-Screen Voices:** NONE | **Location:** VILLAGE_SQUARE_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_078.png` (`BOARD_20.png`, panel 2)
**Animation / Camera Spec:** characters_animations/BUNTY/comedy_scare/, characters_animations/PAPPU/comedy_scare/ + comic thud SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
BUNTY (0.3s–4.6s): "Aaj raat ko kyon?! Abhi dopahar ki dhoop mein chalo naa! Mujhe chakkar aa raha hai!"
SARPANCH (4.9s–9.5s): "Din mein surang ka taala nahin dikhta baaboo, aur Raghav ki aatma sirfa saat baje ke baad hi aati hai."

## SHOT_079 | 00:13:00–00:13:10 | \[NARRATOR_SHOT\] | Zamindar ki khandahar haveli ka muaayna

**Visible Cast:** KAKA, ROHIT, AARAV | **Off-Screen Voices:** NONE | **Location:** ZAMINDAR_RUINS_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_079.png` (`BOARD_20.png`, panel 3)
**Animation / Camera Spec:** Slow pan on shots_160/SHOT_079.png; crisp mountain daylight.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Dopahar mein Kaka, Rohit aur Aarav ne gaon ke kinare zamindar ki tooti-phooti khandahar haveli dekhi. Uske darwaze par vahi purana nishaan tha. Kaka ne muskurakar kaha — galat kaam ka anjam hamesha yahi hota hai."

## SHOT_080 | 00:13:10–00:13:20 | \[NARRATOR_SHOT\] | Gaon ki dukan par sookhe tahakhane ka pata

**Visible Cast:** KAKA, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** VILLAGE_SHOP_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_080.png` (`BOARD_20.png`, panel 4)
**Animation / Camera Spec:** Slow zoom on shots_160/SHOT_080.png; warm local shop ambience.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Gaon ki chhoti dukan par torch ke naye sel kharidte hue dukandar ne Kaka ko bataya ki purane karigron ne sookhe ke dinon mein kuen ki deewar ke andar ek mazaboot patthar ka tahakhana banaya tha."

## SHOT_081 | 00:13:20–00:13:30 | \[NARRATOR_SHOT\] | Rohit ne ki purani charakhi ki marammat

**Visible Cast:** ROHIT, PRIYA, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** BLACK_WELL_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_081.png` (`BOARD_21.png`, panel 1)
**Animation / Camera Spec:** Slow pan on shots_160/SHOT_081.png; gentle metallic oil-creak turning smooth.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Rohit ne samajhadari dikhate hue gaadi se tel laakar kuen ke oopar lagi purani lohe ki charakhi ko chikna kiya, taaki raat ko rassi khinchane mein koi adachan na aae."

## SHOT_082 | 00:13:30–00:13:40 | \[ANIMATED_SHOT\] | Priya ne Aarav ko di surksha siti

**Visible Cast:** AARAV, PRIYA | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_HALL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_082.png` (`BOARD_21.png`, panel 2)
**Animation / Camera Spec:** characters_animations/PRIYA/action/, characters_animations/AARAV/investigate_action/ + cute whistle tweet SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
PRIYA (0.3s–5.4s): "Aarav beta, yeh chamakati siti apne gale mein rakho. Andar koi bhi mushkil ho toh zor se baja dena!"
AARAV (5.7s–9.4s): "Pakka maan! Main aur Kaka bilkul surkshit lautenge!"

## SHOT_083 | 00:13:40–00:13:50 | \[NARRATOR_SHOT\] | Rassi, torch, chok aur aaeene ki taiyari

**Visible Cast:** KAKA, ROHIT, AARAV | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_HALL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_083.png` (`BOARD_21.png`, panel 3)
**Animation / Camera Spec:** Slow pan over gear table on shots_160/SHOT_083.png.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Dharamshala ki mez par mazaboot rassi, teen tez torch, raasta nishaan lagane ke lie safed chok aur ek chhota haath ka aaeena sajaya gaya. Kaka ne kaha — andhere mein roshni hi sabase bada hathiyar hai."

## SHOT_084 | 00:13:50–00:14:00 | \[ANIMATED_SHOT\] | Bunty-Pappu ka chhalani aur tave waala kavach!

**Visible Cast:** BUNTY, PAPPU, PRIYA, AARAV | **Off-Screen Voices:** KAKA | **Location:** GUESTHOUSE_HALL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_084.png` (`BOARD_21.png`, panel 4)
**Animation / Camera Spec:** characters_animations/BUNTY/comedy_scare/, characters_animations/PAPPU/comedy_scare/, characters_animations/PRIYA/action/.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
BUNTY (0.3s–4.5s): "Hum bhoot se ladane ke lie poori tarah taiyar hain! Yeh dekho hamara surksha kavach!"
AARAV (4.8s–9.5s): "Hahaha! Bunty ankal, aap bhoot se ladane jaa rahe ho yaa rasoee mein pakaude talane?!"

## SHOT_085 | 00:14:00–00:14:10 | \[ANIMATED_SHOT\] | Tim ki pakki yojna aur ekjutta

**Visible Cast:** KAKA, ROHIT, PRIYA, AARAV, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_HALL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_085.png` (`BOARD_22.png`, panel 1)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/talking_closeup/ + all hands huddled together.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
KAKA (0.3s–6.4s): "Rohit aur Priya oopar rassi aur gaadi ki headlight sambhalenge, aur hum chaaron neeche surang mein utrenge! Bolo, sab taiyar ho?"
ALL (6.7s–9.4s): "Haan! Hum sab ek saath hain!"

## SHOT_086 | 00:14:10–00:14:20 | \[NARRATOR_SHOT\] | Kaligarh par dhalata laal sooraj

**Visible Cast:** NONE | **Off-Screen Voices:** NONE | **Location:** VILLAGE_SQUARE_DUSK | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_086.png` (`BOARD_22.png`, panel 2)
**Animation / Camera Spec:** Dramatic crimson-to-indigo sunset zoom on shots_160/SHOT_086.png; owl hoot SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Pahadon ke peeche sooraj doob gaya aur aasman gahara neela hone laga. Bargad ke ped ki lambi parachhaee poore chauk par phail gayi. Asli pariksha ki ghadi ab bahut qarib thi."

## SHOT_087 | 00:14:20–00:14:30 | \[NARRATOR_SHOT\] | Shaam chhah bajakar pachapan minute — vidaee

**Visible Cast:** KAKA, ROHIT, PRIYA, AARAV, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_VERANDA | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_087.png` (`BOARD_22.png`, panel 3)
**Animation / Camera Spec:** Slow warm-to-cool zoom on shots_160/SHOT_087.png.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Baramde mein Priya ne Aarav ka maatha chooma. Rohit ne gaadi ki chaabi sambhali aur Kaka apni tez torch lekar sabko saath lie dhundh bhari gali ki or badh chale."

## SHOT_088 | 00:14:30–00:14:40 | \[NARRATOR_SHOT\] | Thik saat baje kohre waale kuen par

**Visible Cast:** KAKA, ROHIT, PRIYA, AARAV, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** BLACK_WELL_NIGHT | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_088.png` (`BOARD_22.png`, panel 4)
**Animation / Camera Spec:** Atmospheric zoom on shots_160/SHOT_088.png; 7 PM temple bell chime + swirling mist.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Mandir ka ghanta phir saat baar goonja. Gaadi kuen ke thik saamne khadi kar di gayi aur Kaka ne mazaboot rassi ko bargad ke vishal tane se kasakar baandh diya."

## SHOT_089 | 00:14:40–00:14:50 | \[ANIMATED_SHOT\] | Kaka sabase pehle kuen mein utre

**Visible Cast:** KAKA, ROHIT, PRIYA | **Off-Screen Voices:** AARAV, BUNTY, PAPPU | **Location:** BLACK_WELL_NIGHT | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_089.png` (`BOARD_23.png`, panel 1)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/walk/, characters_animations/ROHIT/action/ + rope tension SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
KAKA (0.4s–5.2s): "Vaah, meri phurti toh abhi bhi bis saal ke naujvan jaisi hai! Raasta bilkul surkshit hai!"
KAKA (5.5s–9.4s): "Rohit, ab Aarav ko aaram se neeche bhejo!"

## SHOT_090 | 00:14:50–00:15:00 | \[ANIMATED_SHOT\] | Nidar Aarav ki surang mein entri

**Visible Cast:** AARAV, ROHIT, PRIYA | **Off-Screen Voices:** KAKA | **Location:** BLACK_WELL_NIGHT | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_090.png` (`BOARD_23.png`, panel 2)
**Animation / Camera Spec:** characters_animations/AARAV/investigate_action/, characters_animations/ROHIT/action/.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
AARAV (0.3s–4.8s): "Main surkshit neeche pahunch gaya paapa! Andar bahut thand hai lekin sab saaf dikh raha hai!"
ROHIT (5.1s–9.4s): "Shabash beta! Ab Bunty aur Pappu ki baari hai!"

## SHOT_091 | 00:15:00–00:15:10 | \[ANIMATED_SHOT\] | Bunty aur Pappu ka hilta-dulta utarana!

**Visible Cast:** BUNTY, PAPPU, ROHIT, PRIYA | **Off-Screen Voices:** KAKA | **Location:** BLACK_WELL_NIGHT | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_091.png` (`BOARD_23.png`, panel 3)
**Animation / Camera Spec:** characters_animations/BUNTY/comedy_scare/, characters_animations/ROHIT/action/ + comical rope creak SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
BUNTY (0.3s–4.9s): "Rohit bhai, rassi chhodna mat! Mera vazan aaj dar ke maare thoda badh gaya lagata hai!"
ROHIT (5.2s–9.4s): "Haan Bunty, lag toh bilkul yahi raha hai! Dheere-dheere neeche utro!"

## SHOT_092 | 00:15:10–00:15:20 | \[NARRATOR_SHOT\] | Oopar pahare par Rohit aur Priya

**Visible Cast:** ROHIT, PRIYA | **Off-Screen Voices:** NONE | **Location:** BLACK_WELL_NIGHT | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_092.png` (`BOARD_23.png`, panel 4)
**Animation / Camera Spec:** Slow pan on shots_160/SHOT_092.png; SUV headlights off, Priya flashing ready torch signal down.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Oopar zamin par Rohit gaadi ki draiving seat par taiyar baith gaya taaki zaroorat padane par tez headlight jala sake, aur Priya ne rassi thaame neeche do baar torch chamakakar ishara diya."

## SHOT_093 | 00:15:20–00:15:30 | \[ANIMATED_SHOT\] | Gupta surang mein safed chok ka nishaan

**Visible Cast:** KAKA, AARAV, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** SECRET_TUNNEL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_093.png` (`BOARD_24.png`, panel 1)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/walk/, characters_animations/AARAV/walk/, characters_animations/BUNTY/walk/, characters_animations/PAPPU/walk/.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
AARAV (0.3s–5.4s): "Kaka, main deewar par safed chok se tir ka nishaan bana raha hoon, taaki vaapas aane ka raasta kabhi na bhoolen!"
KAKA (5.7s–9.4s): "Bahut badhiya dimagh lagaya hai mere sher!"

## SHOT_094 | 00:15:30–00:15:40 | \[ANIMATED_SHOT\] | Achanak chamagaddon ka jhund!

**Visible Cast:** KAKA, AARAV, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** SECRET_TUNNEL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_094.png` (`BOARD_24.png`, panel 2)
**Animation / Camera Spec:** characters_animations/BUNTY/comedy_scare/, characters_animations/PAPPU/comedy_scare/ + flapping wings SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
BUNTY (0.3s–4.5s): "Aah! Chamagadad! Khoon choosne waale bhoot aa gaye! Bachao!"
KAKA (4.8s–9.5s): "Hahaha! Arre shaant ho jaao Bunty, woh bechare toh is surang ke purane padosi hain!"

## SHOT_095 | 00:15:40–00:15:50 | \[NARRATOR_SHOT\] | Andhere mein goonjati daravni phusphusahat

**Visible Cast:** KAKA, AARAV, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** SECRET_TUNNEL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_095.png` (`BOARD_24.png`, panel 3)
**Animation / Camera Spec:** Slow chilling push-in on shots_160/SHOT_095.png; cold breath mist + echoing ghost whisper SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Surang mein aage badhate hi hawa barfa jaisi thandi ho gayi. Unke munh se safed bhaap nikalane lagi aur andhere mod ke aage se ek daravni aawaz goonji — vaapas laut jaao, andar mat aana!"

## SHOT_096 | 00:15:50–00:16:00 | \[ANIMATED_SHOT\] | Daaeen surang par mila sooraj-zanjeer nishaan

**Visible Cast:** AARAV, KAKA | **Off-Screen Voices:** BUNTY, PAPPU | **Location:** SECRET_TUNNEL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_096.png` (`BOARD_24.png`, panel 4)
**Animation / Camera Spec:** characters_animations/AARAV/investigate_action/, characters_animations/GOVIND_KAKA/talking_closeup/.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
AARAV (0.3s–5.2s): "Kaka, daaeen taraf ki deewar dekhie! Vahi sooraj aur zanjeer waala nishaan bana hai!"
KAKA (5.5s–9.4s): "Bilkul sahi! Asli tahakhana isi daaen raaste par hai!"

## SHOT_097 | 00:16:00–00:16:10 | \[ANIMATED_SHOT\] | Jang laga bhaari lakdi ka darwaza

**Visible Cast:** KAKA, AARAV, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** TUNNEL_CHAMBER_DOOR | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_097.png` (`BOARD_25.png`, panel 1)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/walk/, characters_animations/BUNTY/walk/ + heavy wood groan SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
KAKA (0.3s–4.8s): "Chalo bhaeeyon, yeh darwaza chalis saal se band hai — milakar zor lagate hain!"
AARAV (5.1s–9.4s): "Rukie Kaka! Dhakka dene se nahin khulega — saaid mein ek patthar ka taala bana hai!"

## SHOT_098 | 00:16:10–00:16:20 | \[ANIMATED_SHOT\] | Aarav ne suljhaya patthar ke chakron ka taala

**Visible Cast:** AARAV, KAKA | **Off-Screen Voices:** BUNTY, PAPPU | **Location:** TUNNEL_CHAMBER_DOOR | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_098.png` (`BOARD_25.png`, panel 2)
**Animation / Camera Spec:** characters_animations/AARAV/investigate_action/ + crisp stone gear click SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
AARAV (0.3s–5.6s): "Yeh vahi paheli hai jo kuen ke oopar khudi thi! Sooraj oopar, zanjeer bich mein — yeh dekhie, ghoom gaya!"
KAKA (5.9s–9.4s): "Vaah mere jiniyas! Kamal kar diya toone!"

## SHOT_099 | 00:16:20–00:16:30 | \[NARRATOR_SHOT\] | Aakhiri chakra ghoomte hi khula gupta darwaza

**Visible Cast:** AARAV, KAKA, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** TUNNEL_CHAMBER_DOOR | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_099.png` (`BOARD_25.png`, panel 3)
**Animation / Camera Spec:** Slow dramatic zoom on shots_160/SHOT_099.png; stone dust falling + heavy iron bolt unlatching.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Aakhiri patthar ka chakra ghoomte hi deewar ke andar se bhaari aawaz aaee. Dhool jhadane par Bunty aur Pappu uchhal pade, lekin agle hi pal bhaari lohe ki kundi khud-ba-khud khul gayi."

## SHOT_100 | 00:16:30–00:16:40 | \[NARRATOR_SHOT\] | 1986 ke gupta tahakhane mein pravesh

**Visible Cast:** KAKA, AARAV, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** SECRET_CHAMBER | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_100.png` (`BOARD_25.png`, panel 4)
**Animation / Camera Spec:** Wide eerie pan on shots_160/SHOT_100.png; 4 flashlight beams illuminating the rusted tin chest.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Chaaron ne us gol prachin patthar ke tahakhane mein kadam rakha. Makadi ke jalon ke bich bichon-bich ek patthar ke chabootre par jang laga huaa ek purana lohe ka sandook rakha tha."

## SHOT_101 | 00:16:40–00:16:50 | \[NARRATOR_SHOT\] | Deewar par Raghav ke aakhiri shabda

**Visible Cast:** KAKA, AARAV, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** SECRET_CHAMBER | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_101.png` (`BOARD_26.png`, panel 1)
**Animation / Camera Spec:** Emotional slow zoom-in on shots_160/SHOT_101.png reading 'MAIN CHOR NAHI HOON - RAGHAV'.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Tabhi torch ki roshni deewar par koyle se likhe shabdon par padi — main chor nahin hoon, Raghav. Yeh padhakar chaaron ki aankhen nam ho gaeen aur kamara sannate mein doob gaya."

## SHOT_102 | 00:16:50–00:17:00 | \[ANIMATED_SHOT\] | Achanak tahakhane mein badhi barphili thand

**Visible Cast:** KAKA, BUNTY, PAPPU | **Off-Screen Voices:** AARAV | **Location:** SECRET_CHAMBER | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_102.png` (`BOARD_26.png`, panel 2)
**Animation / Camera Spec:** characters_animations/PAPPU/comedy_scare/, characters_animations/GOVIND_KAKA/talking_closeup/ + pebble-fall SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
PAPPU (0.3s–4.8s): "Kaka, jaldi kijie! Chhat se kankad gir rahe hain aur hawa achanak barfa jaisi thandi ho gayi hai!"
KAKA (5.1s–9.4s): "Chinta mat karo, main abhi yeh sandook kholta hoon!"

## SHOT_103 | 00:17:00–00:17:10 | \[NARRATOR_SHOT\] | Sandook mein mile asli kaghzat aur angoothi

**Visible Cast:** KAKA, AARAV | **Off-Screen Voices:** BUNTY, PAPPU | **Location:** SECRET_CHAMBER | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_103.png` (`BOARD_26.png`, panel 3)
**Animation / Camera Spec:** Close-up zoom on shots_160/SHOT_103.png; gleaming gold Zamindar ring and oilcloth deeds.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Kaka ne jang laga taala toda. Andar momjama mein surkshit rakhe unnees sau chhiyasi ke gaon ki zamin ke asli kaghzat, gaon ki muhar aur zamindar ki sone ki angoothi mil gayi."

## SHOT_104 | 00:17:10–00:17:20 | \[ANIMATED_SHOT\] | Raghav ki begunahi ka pakka saboot

**Visible Cast:** AARAV, KAKA | **Off-Screen Voices:** NONE | **Location:** SECRET_CHAMBER | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_104.png` (`BOARD_26.png`, panel 4)
**Animation / Camera Spec:** characters_animations/AARAV/investigate_action/, characters_animations/GOVIND_KAKA/talking_closeup/.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
AARAV (0.3s–5.2s): "Kaka, ismen sab kuch likha hai! Ab poora gaon maan lega ki Raghav ankal bilkul nirdosh the!"
KAKA (5.5s–9.4s): "Jit hamari huee beta! Ab chalo jaldi bahar nikalate hain!"

## SHOT_105 | 00:17:20–00:17:30 | \[NARRATOR_SHOT\] | Oopar kuen se phoota kaale dhuen ka toofan

**Visible Cast:** ROHIT, PRIYA | **Off-Screen Voices:** NONE | **Location:** BLACK_WELL_NIGHT | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_105.png` (`BOARD_27.png`, panel 1)
**Animation / Camera Spec:** Dramatic exterior zoom on shots_160/SHOT_105.png; erupting black smoke + violent wind.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Udhar oopar zamin par achanak kaale kuen se bhayanak kaale dhuen ka bavandar phoot pada. Priya ke haath ki rassi zor se khinchi aur Rohit tezi se gaadi ki seat ki taraf lapaka."

## SHOT_106 | 00:17:30–00:17:40 | \[ANIMATED_SHOT\] | Tahakhane ka darwaza dhadam se band!

**Visible Cast:** KAKA, AARAV, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** SECRET_CHAMBER | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_106.png` (`BOARD_27.png`, panel 2)
**Animation / Camera Spec:** characters_animations/BUNTY/comedy_scare/, characters_animations/PAPPU/comedy_scare/ + deafening slam boom.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
BUNTY (0.3s–4.9s): "Darwaza apne aap band ho gaya! Yeh toh khul hi nahin raha — hum andar phans gaye!"
PAPPU (5.2s–9.4s): "Dekho, darwaze ke neeche se kaala dhuaan andar aa raha hai!"

## SHOT_107 | 00:17:40–00:17:50 | \[NARRATOR_SHOT\] | Tahakhane mein phailta kaala dhuaan

**Visible Cast:** KAKA, AARAV, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** SECRET_CHAMBER | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_107.png` (`BOARD_27.png`, panel 3)
**Animation / Camera Spec:** Tense zoom on shots_160/SHOT_107.png; black mist tendrils crawling across stone floor.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Kaale dhuen ki lapaten saamp ki tarah unke pairon ke chaaron or lipatane lagin. Kaka ne asli kaghzat apni kamiz ke andar surkshit rakhe aur dhaal banakar Aarav ke aage khade ho gaye."

## SHOT_108 | 00:17:50–00:18:00 | \[ANIMATED_SHOT\] | Kaale kuen ke pret ka raudra roop!

**Visible Cast:** GHOST_KAALA_KUAN | **Off-Screen Voices:** KAKA, AARAV | **Location:** SECRET_CHAMBER | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_108.png` (`BOARD_27.png`, panel 4)
**Animation / Camera Spec:** characters_animations/KAALA_KUAN_PRET/roar_and_climax/ + full lower-jaw demonic Rhubarb lip-sync + violin sting.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
GHOST (0.3s–9.3s): "Chor! Tum bhi mere gaon ke kaghzat churane aae ho?! Chalis saal baad phir dhokha! Aaj yahan se koi zinda bahar nahin jaega!"

## SHOT_109 | 00:18:00–00:18:10 | \[ANIMATED_SHOT\] | Kaka ne samajhane ki koshish ki

**Visible Cast:** KAKA, GHOST_KAALA_KUAN | **Off-Screen Voices:** AARAV | **Location:** SECRET_CHAMBER | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_109.png` (`BOARD_28.png`, panel 1)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/govinda_comedy/, characters_animations/KAALA_KUAN_PRET/roar_and_climax/.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
KAKA (0.3s–4.9s): "Arre bhai, suno toh! Hum chor nahin, tumhein insaaf dilane aae hain!"
GHOST (5.2s–9.4s): "Jhooth! Sab jhooth bolte hain! Ab mera gussa dekho!"

## SHOT_110 | 00:18:10–00:18:20 | \[ANIMATED_SHOT\] | Pappu ne khincha oopar waala gupta haindal!

**Visible Cast:** AARAV, BUNTY, PAPPU | **Off-Screen Voices:** KAKA | **Location:** SECRET_CHAMBER | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_110.png` (`BOARD_28.png`, panel 2)
**Animation / Camera Spec:** characters_animations/AARAV/investigate_action/, characters_animations/PAPPU/comedy_scare/ (stretching lever pose).

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
AARAV (0.3s–4.8s): "Pappu ankal! Aap sabase lambe ho — darwaze ke oopar waala woh lohe ka haindal khincho!"
PAPPU (5.1s–9.4s): "Khinch diya! Darwaza khul gaya — ab jaan bachakar bhaago!"

## SHOT_111 | 00:18:20–00:18:30 | \[ANIMATED_SHOT\] | Kaka ka aaeene waala tez flaish!

**Visible Cast:** KAKA, GHOST_KAALA_KUAN | **Off-Screen Voices:** NONE | **Location:** SECRET_CHAMBER | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_111.png` (`BOARD_28.png`, panel 3)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/govinda_comedy/, characters_animations/KAALA_KUAN_PRET/roar_and_climax/ + blinding flash SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
KAKA (0.3s–5.2s): "Yeh lo meri aaeene waali flaish photographi, bhai! Ab bhaago tim, surang se bahar niklo!"
GHOST (5.5s–9.4s): "Aah! Meri aankhen! Tum kahan bhagoge?!"

## SHOT_112 | 00:18:30–00:18:40 | \[NARRATOR_SHOT\] | Surang mein shuroo huee janleva daud!

**Visible Cast:** KAKA, AARAV, BUNTY, PAPPU, GHOST_KAALA_KUAN | **Off-Screen Voices:** NONE | **Location:** SECRET_TUNNEL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_112.png` (`BOARD_28.png`, panel 4)
**Animation / Camera Spec:** Dynamic zoom on shots_160/SHOT_112.png; pounding heartbeat + roaring chase music.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Chaaron log jaan bachakar tahakhane se bahar andheri surang mein daud pade, lekin thik unke peeche laal aankhon waala pret hawa mein udta huaa tezi se unka pichha kar raha tha."

## SHOT_113 | 00:18:40–00:18:50 | \[ANIMATED_SHOT\] | Andheri surang mein tez bhagamabhag

**Visible Cast:** KAKA, AARAV, BUNTY, PAPPU | **Off-Screen Voices:** GHOST_KAALA_KUAN | **Location:** SECRET_TUNNEL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_113.png` (`BOARD_29.png`, panel 1)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/run/, characters_animations/AARAV/run/, characters_animations/BUNTY/run/, characters_animations/PAPPU/run/ on scrolling tunnel.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
AARAV (0.3s–4.8s): "Sab tez daudo! Mere safed chok ke nishaan saamne dikh rahe hain!"
BUNTY (5.1s–9.4s): "Meri chhalani gir gayi! Arre mere pairon mein hawa bhar gayi hai, aaj toh rikorda toot jaega!"

## SHOT_114 | 00:18:50–00:19:00 | \[ANIMATED_SHOT\] | Hawa mein udta pichha karata pret

**Visible Cast:** GHOST_KAALA_KUAN | **Off-Screen Voices:** NONE | **Location:** SECRET_TUNNEL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_114.png` (`BOARD_29.png`, panel 2)
**Animation / Camera Spec:** characters_animations/KAALA_KUAN_PRET/hover_chase/ with crimson aura + sparking chain SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
GHOST (0.4s–9.2s): "Mere kaghzat vaapas karo! Is surang se tum bachakar nahin nikal sakate!"

## SHOT_115 | 00:19:00–00:19:10 | \[ANIMATED_SHOT\] | Phisalakar gire Bunty ko Kaka ne bachaya

**Visible Cast:** BUNTY, KAKA, AARAV | **Off-Screen Voices:** PAPPU | **Location:** SECRET_TUNNEL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_115.png` (`BOARD_29.png`, panel 3)
**Animation / Camera Spec:** characters_animations/BUNTY/comedy_scare/, characters_animations/GOVIND_KAKA/run/ + heroic lift.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
BUNTY (0.3s–4.8s): "Kaka, main phisal gaya! Aap log bhaago, mujhe yahin chhod do!"
KAKA (5.1s–9.5s): "Arre Kaka apni tim ko kabhi peeche nahin chhodta! Uth mere sher, daud!"

## SHOT_116 | 00:19:10–00:19:20 | \[NARRATOR_SHOT\] | Kuen ke chabootre par pahunchakar oopar torch ka ishara

**Visible Cast:** AARAV, KAKA, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** WELL_BOTTOM_LEDGE | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_116.png` (`BOARD_29.png`, panel 4)
**Animation / Camera Spec:** Dynamic upward zoom on shots_160/SHOT_116.png; flashlight beam shooting straight up the dark well shaft.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Chaaron log hamphate hue vaapas kaale kuen ke patthar ke chabootre par pahunch gaye. Aarav ne turant apni tez torch sidhe oopar aasman ki taraf chamakaee taaki Rohit aur Priya ko ishara mil sake."

## SHOT_117 | 00:19:20–00:19:30 | \[NARRATOR_SHOT\] | Surang ke mod par chok ke nishaan ne bachaya

**Visible Cast:** KAKA, AARAV, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** SECRET_TUNNEL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_117.png` (`BOARD_30.png`, panel 1)
**Animation / Camera Spec:** Fast zoom on shots_160/SHOT_117.png; white chalk arrow glowing in torchlight.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Dorahe par ghabaraya huaa Bunty band gali ki taraf mudne hi waala tha ki Aarav ne uski baanh pakad li aur deewar par chamakate apne chok ke tir ki or ishara karke sabko sahi raaste par mod diya."

## SHOT_118 | 00:19:30–00:19:40 | \[ANIMATED_SHOT\] | Pappu ke tave ki tanatanati comedy!

**Visible Cast:** PAPPU, BUNTY, GHOST_KAALA_KUAN | **Off-Screen Voices:** KAKA | **Location:** SECRET_TUNNEL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_118.png` (`BOARD_30.png`, panel 2)
**Animation / Camera Spec:** characters_animations/PAPPU/run/, characters_animations/KAALA_KUAN_PRET/hover_chase/ + loud metal CLANG SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
PAPPU (0.3s–5.2s): "Aah! Mera lohe ka tava gir gaya — par jaan bachi toh lakhon paae!"
BUNTY (5.5s–9.4s): "Tave ki aawaz se bhoot ruk gaya! Bhaago Pappu, chhalang lagao!"

## SHOT_119 | 00:19:40–00:19:50 | \[ANIMATED_SHOT\] | Kaka ke pair se lipta kaala dhuaan

**Visible Cast:** KAKA, GHOST_KAALA_KUAN | **Off-Screen Voices:** AARAV | **Location:** SECRET_TUNNEL | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_119.png` (`BOARD_30.png`, panel 3)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/run/ + bright downward torch flash.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
KAKA (0.3s–5.4s): "Oye! Pair chhod mera, naye joote hain! Yeh le torch ki tez roshni!"
NARRATOR (5.7s–9.4s): "Tez roshni padate hi kaala dhuaan peeche hata aur Kaka tezi se kuen ke chabootre par pahunch gaye."

## SHOT_120 | 00:19:50–00:20:00 | \[ANIMATED_SHOT\] | Aarav ne bajaee Priya ki surksha siti!

**Visible Cast:** AARAV, ROHIT, PRIYA | **Off-Screen Voices:** NONE | **Location:** WELL_BOTTOM_LEDGE | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_120.png` (`BOARD_30.png`, panel 4)
**Animation / Camera Spec:** characters_animations/AARAV/investigate_action/ (whistle pose) + piercing echoing whistle SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
AARAV (0.3s–4.8s): "Paapa! Maan! Oopar se tez roshni jalao — hum kuen ke neeche aa gaye hain!"
PRIYA (5.1s–9.4s): "Rohit! Aarav ki siti baji — jaldi gaadi ki headlight on karo!"

## SHOT_121 | 00:20:00–00:20:10 | \[NARRATOR_SHOT\] | Kuen ke bhitar phooti gaadi ki tez headlight

**Visible Cast:** ROHIT, PRIYA | **Off-Screen Voices:** NONE | **Location:** BLACK_WELL_NIGHT | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_121.png` (`BOARD_31.png`, panel 1)
**Animation / Camera Spec:** Dramatic zoom on shots_160/SHOT_121.png; blazing procedural white headlight beams cutting through black fog.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Rohit ne turant nili gaadi ki tez headlight jala di aur Priya ne chamakati laltain kuen mein jhukaee. Safed roshni ki kirnen kaale dhuen ko chirti huee sidhe neeche jaa pahunchin."

## SHOT_122 | 00:20:10–00:20:20 | \[NARRATOR_SHOT\] | Bunty-Pappu oopar chadhe, Kaka-Aarav phans gaye!

**Visible Cast:** GHOST_KAALA_KUAN, KAKA, AARAV, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** WELL_BOTTOM_LEDGE | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_122.png` (`BOARD_31.png`, panel 2)
**Animation / Camera Spec:** High-stakes zoom on shots_160/SHOT_122.png; swirling black smoke wrapping around rope.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Bunty aur Pappu rassi pakadakar kisi tarah oopar ki sidhiyon par chadh gaye, lekin usi pal pret ne kaale dhuen se raasta rok liya. Kaka aur Aarav neeche patthar ke chabootre par ghir gaye."

## SHOT_123 | 00:20:20–00:20:30 | \[ANIMATED_SHOT\] | Rohit-Priya ne Bunty aur Pappu ko bahar khincha

**Visible Cast:** ROHIT, PRIYA, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** BLACK_WELL_NIGHT | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_123.png` (`BOARD_31.png`, panel 3)
**Animation / Camera Spec:** characters_animations/ROHIT/action/, characters_animations/PRIYA/action/, characters_animations/BUNTY/comedy_scare/.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
PRIYA (0.3s–4.8s): "He bhagavan! Kaka aur Aarav abhi bhi neeche phanse hue hain! Rohit, kuch kijie!"
BUNTY (5.1s–9.4s): "Bhaabhi, neeche woh bhayanak pret bilkul unke saamne khada hai!"

## SHOT_124 | 00:20:30–00:20:40 | \[NARRATOR_SHOT\] | Chabootre par aakhiri ghamasan ki ghadi

**Visible Cast:** KAKA, AARAV, GHOST_KAALA_KUAN | **Off-Screen Voices:** NONE | **Location:** WELL_BOTTOM_LEDGE | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_124.png` (`BOARD_31.png`, panel 4)
**Animation / Camera Spec:** Dramatic low-angle zoom-in on shots_160/SHOT_124.png; roaring wind + dark red glow.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Vishal pret apne tikhe panje uthae Kaka aur Aarav ke bilkul saamne khada tha. Peeche patthar ki deewar thi aur bhagne ka koi raasta nahin tha. Lekin Govind Kaka ke chehre par zara saa bhi dar nahin tha."

## SHOT_125 | 00:20:40–00:20:50 | \[ANIMATED_SHOT\] | Nidar Kaka ek kadam aage badhe

**Visible Cast:** KAKA | **Off-Screen Voices:** GHOST_KAALA_KUAN | **Location:** WELL_BOTTOM_LEDGE | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_125.png` (`BOARD_32.png`, panel 1)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/talking_closeup/ + calm heroic flute & strings.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
KAKA (0.3s–9.4s): "Raghav bhai... Ruk jaao! Main tumse darakar bhagne waala nahin hoon! Aaj chalis saal ka anyay yahin khatma hone aaya hai!"

## SHOT_126 | 00:20:50–00:21:00 | \[ANIMATED_SHOT\] | Apna naam sunakar tham gaya pret

**Visible Cast:** GHOST_KAALA_KUAN | **Off-Screen Voices:** KAKA | **Location:** WELL_BOTTOM_LEDGE | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_126.png` (`BOARD_32.png`, panel 2)
**Animation / Camera Spec:** characters_animations/KAALA_KUAN_PRET/roar_and_climax/ + stunned trembling echo.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
GHOST (0.4s–9.2s): "Raghav...? Chalis saal baad... Aaj kisi ne mera asli naam liya... Tum mujhe kaise jante ho?!"

## SHOT_127 | 00:21:00–00:21:10 | \[NARRATOR_SHOT\] | Oopar sabaki sansen tham gaeen

**Visible Cast:** ROHIT, PRIYA, BUNTY, PAPPU | **Off-Screen Voices:** KAKA | **Location:** BLACK_WELL_NIGHT | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_127.png` (`BOARD_32.png`, panel 3)
**Animation / Camera Spec:** Quiet suspense pan on shots_160/SHOT_127.png; warm glow rising from well.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Kuen ke oopar khade Rohit, Priya, Bunty aur Pappu sansen rokakar neeche jhaank rahe the. Andheri gaharaee se Kaka ki shaant aur nidar aawaz saaf oopar goonj rahi thi."

## SHOT_128 | 00:21:10–00:21:20 | \[ANIMATED_SHOT\] | Kaka ne dikhae 1986 ke asli kaghzat

**Visible Cast:** KAKA, GHOST_KAALA_KUAN | **Off-Screen Voices:** NONE | **Location:** WELL_BOTTOM_LEDGE | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_128.png` (`BOARD_32.png`, panel 4)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/govinda_comedy/ (compassionate pose) + golden beam highlight.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
KAKA (0.3s–9.4s): "Dekho Raghav bhai! Yeh kaghzat hum churane nahin, poore gaon ko tumhari eemandari ka saboot dikhane aae hain! Tum chor nahin, is gaon ke sachche rakshak the!"

## SHOT_129 | 00:21:20–00:21:30 | \[ANIMATED_SHOT\] | Aarav ne khola peetal ka loket

**Visible Cast:** AARAV, KAKA, GHOST_KAALA_KUAN | **Off-Screen Voices:** NONE | **Location:** WELL_BOTTOM_LEDGE | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_129.png` (`BOARD_33.png`, panel 1)
**Animation / Camera Spec:** characters_animations/AARAV/investigate_action/ (holding locket) + warm emotional music.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
AARAV (0.3s–9.4s): "Raghav ankal, yeh aapka loket hai! Ismen aapki patni aur beti ki tasveer hai. Ab koi aapko galat nahin kahega — aap hamare gaon ke hiro hain!"

## SHOT_130 | 00:21:30–00:21:40 | \[NARRATOR_SHOT\] | Laal aankhon se nikla sunahara aansoo

**Visible Cast:** GHOST_KAALA_KUAN | **Off-Screen Voices:** NONE | **Location:** WELL_BOTTOM_LEDGE | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_130.png` (`BOARD_33.png`, panel 2)
**Animation / Camera Spec:** Emotional close-up zoom on shots_160/SHOT_130.png; red eyes softening to warm amber-gold.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Us chhote se bachche ke sachche shabda sunte hi pret ki angare jaisi laal aankhen dheere-dheere shaant sunahari ho gaeen. Chalis saal ka gussa pighal gaya aur uski aankh se prakash ka ek aansoo tapak pada."

## SHOT_131 | 00:21:40–00:21:50 | \[ANIMATED_SHOT\] | Kaka ka insaaf ka vaada

**Visible Cast:** KAKA, AARAV, GHOST_KAALA_KUAN | **Off-Screen Voices:** NONE | **Location:** WELL_BOTTOM_LEDGE | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_131.png` (`BOARD_33.png`, panel 3)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/talking_closeup/, characters_animations/KAALA_KUAN_PRET/roar_and_climax/.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
KAKA (0.3s–6.4s): "Mera vaada hai Raghav bhai — aaj subah hote hi poora Kaligarh tumhari sachchai janega aur tumhara parivar phir se sir uthakar jiega!"
GHOST (6.7s–9.4s): "Dhanyavad... Aapne mujhe aazad kar diya."

## SHOT_132 | 00:21:50–00:22:00 | \[NARRATOR_SHOT\] | Toot gayi jang lagi lohe ki zanjeer!

**Visible Cast:** GHOST_KAALA_KUAN | **Off-Screen Voices:** NONE | **Location:** WELL_BOTTOM_LEDGE | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_132.png` (`BOARD_33.png`, panel 4)
**Animation / Camera Spec:** Magical close-up zoom on shots_160/SHOT_132.png; golden sparks shattering the iron shackle + chime SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Agle hi pal Raghav ki kalaee mein bandhi woh chalis saal purani jang lagi lohe ki zanjeer sunahari roshni se chamak uthi aur chhote-chhote sunahare jugnuon ki tarah tootakar bikhar gayi."

## SHOT_133 | 00:22:00–00:22:10 | \[NARRATOR_SHOT\] | Sunahari roshni mein aazad hue Raghav

**Visible Cast:** GHOST_KAALA_KUAN, KAKA, AARAV | **Off-Screen Voices:** NONE | **Location:** WELL_BOTTOM_LEDGE | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_133.png` (`BOARD_34.png`, panel 1)
**Animation / Camera Spec:** Warm glowing zoom on shots_160/SHOT_133.png; peaceful golden silhouette folding hands in Namaste.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Bhayanak kaala dhuaan hamesha ke lie gaayab ho gaya. Uski jagah shaant aur muskurate hue naujvan Raghav ki sunahari aakriti ne haath jodakar Kaka aur Aarav ko pranam kiya."

## SHOT_134 | 00:22:10–00:22:20 | \[NARRATOR_SHOT\] | Taron bhare aasman mein vilin huee roshni

**Visible Cast:** NONE | **Off-Screen Voices:** NONE | **Location:** BLACK_WELL_NIGHT | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_134.png` (`BOARD_34.png`, panel 2)
**Animation / Camera Spec:** Sweeping wide zoom on shots_160/SHOT_134.png; golden light column rising into starry Himalayan sky.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Kaale kuen se sunahare prakash ki ek divya kiran bargad ke ped ko chirti huee taron bhare aasman mein oopar uth gayi. Dekhte hi dekhte poore Kaligarh ka kaala kohra hamesha ke lie chhant gaya."

## SHOT_135 | 00:22:20–00:22:30 | \[NARRATOR_SHOT\] | Gaon valon ne khushi se khole darwaze

**Visible Cast:** SARPANCH, DADI | **Off-Screen Voices:** NONE | **Location:** VILLAGE_SQUARE_NIGHT | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_135.png` (`BOARD_34.png`, panel 3)
**Animation / Camera Spec:** Warm wide pan on shots_160/SHOT_135.png; cottages lighting up one by one.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Aasman mein chamakati us shaant roshni ko dekhakar poore gaon ke gharon ki khidkiyan aur darwaze khulne lage. Sarpanch aur daadi ki aankhon mein chalis saal baad khushi ke aansoo the."

## SHOT_136 | 00:22:30–00:22:40 | \[ANIMATED_SHOT\] | Parivar ka jit waala gale milna!

**Visible Cast:** KAKA, AARAV, ROHIT, PRIYA, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** BLACK_WELL_NIGHT | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_136.png` (`BOARD_34.png`, panel 4)
**Animation / Camera Spec:** characters_animations/PRIYA/action/ (hug), characters_animations/GOVIND_KAKA/govinda_comedy/ + joyful music.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
ROHIT (0.3s–4.8s): "Kaka aur Aarav, tum donon ne aaj sachamuch kamal kar diya! Hum sabko tum par garva hai!"
PRIYA (5.1s–9.4s): "Mera bahadur beta! Aur Kaka, aapke bina yeh kabhi sambhav nahin tha!"

## SHOT_137 | 00:22:40–00:22:50 | \[NARRATOR_SHOT\] | Shanti aur khushhali ki nayi subah

**Visible Cast:** NONE | **Off-Screen Voices:** NONE | **Location:** VILLAGE_SQUARE_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_137.png` (`BOARD_35.png`, panel 1)
**Animation / Camera Spec:** Bright sunlit wide pan on shots_160/SHOT_137.png; marigold garlands on the peaceful well.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Agli subah Kaligarh mein dashakon baad ek nayi aur nidar savera huaa. Bargad ke ped aur gende ke phoolon se saje us kuen ke paas ab gaon ke bachche bina kisi dar ke khel rahe the."

## SHOT_138 | 00:22:50–00:23:00 | \[ANIMATED_SHOT\] | Panchayat mein sabit huee Raghav ki eemandari

**Visible Cast:** KAKA, ROHIT, AARAV, SARPANCH, DADI | **Off-Screen Voices:** PRIYA | **Location:** VILLAGE_SQUARE_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_138.png` (`BOARD_35.png`, panel 2)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/talking_closeup/, characters_animations/AARAV/investigate_action/ + applause SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
SARPANCH (0.3s–6.5s): "Aaj poore gaon ke saamne sabooton se sabit ho gaya — Raghav chor nahin, hamare gaon ke sabase sachche rakshak the!"
KAKA (6.8s–9.4s): "Sachchai ki hamesha jit hoti hai!"

## SHOT_139 | 00:23:00–00:23:10 | \[ANIMATED_SHOT\] | Aarav ne lautaya Raghav ka loket

**Visible Cast:** AARAV, DADI, PRIYA | **Off-Screen Voices:** KAKA | **Location:** VILLAGE_SQUARE_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_139.png` (`BOARD_35.png`, panel 3)
**Animation / Camera Spec:** characters_animations/AARAV/talking_closeup/, characters_animations/PRIYA/talking_closeup/.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
AARAV (0.3s–4.9s): "Daadi, yeh Raghav ankal ka loket kripya unke parivar ko de dijie."
DADI (5.2s–9.4s): "Jite raho mere laal! Bhagavan tumhein hamesha aise hi bahadur banae rakhe!"

## SHOT_140 | 00:23:10–00:23:20 | \[ANIMATED_SHOT\] | Raghav ki beti mina ki khushi ke aansoo

**Visible Cast:** MEENA, DADI, SARPANCH, KAKA | **Off-Screen Voices:** NONE | **Location:** VILLAGE_SQUARE_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_140.png` (`BOARD_35.png`, panel 4)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/talking_closeup/ + warm emotional strings.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
MEENA (0.3s–6.4s): "Chalis saal baad aaj mere pitaji ko unka khoya huaa samman vaapas mila hai... Aap sabaka bahut-bahut dhanyavad!"
KAKA (6.7s–9.4s): "Dhanyavad is chhote jasoos Aarav ko dijie!"

## SHOT_141 | 00:23:20–00:23:30 | \[ANIMATED_SHOT\] | Mina ne Kaka aur Aarav ko kiya pranam

**Visible Cast:** MEENA, KAKA, AARAV, PRIYA | **Off-Screen Voices:** NONE | **Location:** VILLAGE_SQUARE_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_141.png` (`BOARD_36.png`, panel 1)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/talking_closeup/, characters_animations/AARAV/talking_closeup/.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
MEENA (0.3s–4.8s): "Aap donon mere parivar ke lie farishte banakar aae hain, bhagavan aapko hamesha khush rakhe!"
KAKA (5.1s–9.4s): "Arre beti, yeh toh hamara farza tha — sachchai ki madad karana sabase bada dharma hai!"

## SHOT_142 | 00:23:30–00:23:40 | \[NARRATOR_SHOT\] | Gaon ke bachchon ki hansi aur khel

**Visible Cast:** AARAV, KAKA | **Off-Screen Voices:** NONE | **Location:** BLACK_WELL_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_142.png` (`BOARD_36.png`, panel 2)
**Animation / Camera Spec:** Joyful slow pan on shots_160/SHOT_142.png; children laughing SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Jis kuen ke paas shaam ko koi jhankane se bhi darata tha, aaj wahan bachchon ki hansi goonj rahi thi. Aarav ne bhi apne naye gaon ke doston ko haath hilakar muskurate hue vida kaha."

## SHOT_143 | 00:23:40–00:23:50 | \[ANIMATED_SHOT\] | Poore gaon ke saath Kaka ki selphi!

**Visible Cast:** KAKA, ROHIT, PRIYA, AARAV, BUNTY, PAPPU, SARPANCH, DADI | **Off-Screen Voices:** NONE | **Location:** BLACK_WELL_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_143.png` (`BOARD_36.png`, panel 3)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/govinda_comedy/ (selfie pose) + camera shutter flash SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
KAKA (0.3s–5.4s): "Bhoot ke saath nahin toh kya huaa — poore Kaligarh gaon ke saath ek suparahit selphi toh banati hai!"
ALL (5.7s–9.2s): "Chiz! Kaka zindabad!"

## SHOT_144 | 00:23:50–00:24:00 | \[ANIMATED_SHOT\] | Bargad ke neeche garama-garam jalebi ka jashn

**Visible Cast:** KAKA, ROHIT, PRIYA, AARAV, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** VILLAGE_SQUARE_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_144.png` (`BOARD_36.png`, panel 4)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/govinda_comedy/ (dance pose) + festive dholak beat.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
KAKA (0.3s–5.4s): "Arre vaah! Bhoot bhagane ke baad garama-garam jalebi mil jaae, toh safar ka maza doguna ho jaata hai!"
AARAV (5.7s–9.4s): "Kaka, aapka daans dekhakar toh sab jhoom uthe!"

## SHOT_145 | 00:24:00–00:24:10 | \[ANIMATED_SHOT\] | Bunty aur Pappu ki jhoothi bahaduri!

**Visible Cast:** BUNTY, PAPPU, AARAV | **Off-Screen Voices:** KAKA | **Location:** VILLAGE_SQUARE_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_145.png` (`BOARD_37.png`, panel 1)
**Animation / Camera Spec:** characters_animations/BUNTY/comedy_scare/ (bragging pose), characters_animations/PAPPU/comedy_scare/ (karate pose).

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
BUNTY (0.3s–4.8s): "Mainne toh bhoot ki aankhon mein aankhen dalakar kaha — oye, sidha khada ho jaa!"
PAPPU (5.1s–9.4s): "Aur mainne use apne ek hi karate panch mein hawa mein uda diya tha!"

## SHOT_146 | 00:24:10–00:24:20 | \[ANIMATED_SHOT\] | Chhoti bakari ne udae donon ke hosh!

**Visible Cast:** BUNTY, PAPPU, KAKA, ROHIT, PRIYA, AARAV | **Off-Screen Voices:** NONE | **Location:** VILLAGE_SQUARE_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_146.png` (`BOARD_37.png`, panel 2)
**Animation / Camera Spec:** characters_animations/BUNTY/comedy_scare/ (mid-air shriek), characters_animations/PAPPU/comedy_scare/ (jump) + goat 'MAAA!' SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
BUNTY (0.3s–4.6s): "Aah! Bachao! Bhoot vaapas aa gaya! Kaka, mujhe apni god mein utha lo!"
KAKA (4.9s–9.5s): "Hahaha! Arre bade bahadur, peeche dekho — woh bhoot nahin, ek chhoti si bakari hai!"

## SHOT_147 | 00:24:20–00:24:30 | \[NARRATOR_SHOT\] | Aarav ki jasoosi diary — kes nambar van poora!

**Visible Cast:** AARAV, KAKA | **Off-Screen Voices:** NONE | **Location:** BLACK_WELL_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_147.png` (`BOARD_37.png`, panel 3)
**Animation / Camera Spec:** Warm close-up zoom on shots_160/SHOT_147.png showing 'Case #1: SOLVED!'.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Bargad ki chhaanv mein baithakar Aarav ne apni edvenchar diary mein kes nambar van ke aage bada saa sahi ka nishaan lagaya. Kaka ne muskurate hue apne is honhar bhatije ke sir par haath phera."

## SHOT_148 | 00:24:30–00:24:40 | \[ANIMATED_SHOT\] | Kaka ka dil chhoo lene waala sandesh

**Visible Cast:** KAKA, AARAV | **Off-Screen Voices:** NONE | **Location:** BLACK_WELL_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_148.png` (`BOARD_37.png`, panel 4)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/talking_closeup/ + warm inspiring melody.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
KAKA (0.2s–9.5s): "Hamesha yaad rakhana beta — dar hamein tab tak hi darata hai jab tak hum usse bhagte hain. Himmat karke sach ke saath khade ho jaao, toh bade se bada khatara bhi haar maan leta hai!"

## SHOT_149 | 00:24:40–00:24:50 | \[ANIMATED_SHOT\] | Rohit aur Priya ka garva bhara pal

**Visible Cast:** ROHIT, PRIYA, KAKA, AARAV | **Off-Screen Voices:** NONE | **Location:** BLACK_WELL_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_149.png` (`BOARD_38.png`, panel 1)
**Animation / Camera Spec:** characters_animations/ROHIT/talking_closeup/, characters_animations/PRIYA/talking_closeup/.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
ROHIT (0.3s–4.8s): "Kaka, aap sach mein lajvab hain. Aaj hum sabne aapse himmat ka asli paath sikha."
PRIYA (5.1s–9.4s): "Aur Aarav ne bhi sikh liya ki sachchai ke raaste par dar ki koi jagah nahin hoti."

## SHOT_150 | 00:24:50–00:25:00 | \[NARRATOR_SHOT\] | Vapsi ke lie gaadi mein saman bandhana

**Visible Cast:** KAKA, ROHIT, PRIYA, AARAV, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** GUESTHOUSE_EXTERIOR | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_150.png` (`BOARD_38.png`, panel 2)
**Animation / Camera Spec:** Bright sunlit pan on shots_160/SHOT_150.png.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Vapsi ka waqt ho gaya tha. Sabne milakar nili gaadi par saman bandha. Is baar Bunty ka suitcase kafi halka tha kyonki usne apne atirikta kambal pyar se gaon ki daadi ko de die the."

## SHOT_151 | 00:25:00–00:25:10 | \[NARRATOR_SHOT\] | Kaligarh gaon se bhavuk vidaee

**Visible Cast:** KAKA, ROHIT, PRIYA, AARAV, BUNTY, PAPPU, SARPANCH, DADI | **Off-Screen Voices:** NONE | **Location:** VILLAGE_SQUARE_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_151.png` (`BOARD_38.png`, panel 3)
**Animation / Camera Spec:** Warm sunlit zoom-out on shots_160/SHOT_151.png.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Sarpanch ne Govind Kaka ko gende ke phoolon ki maala pahanaee. Daadi aur gaon ke sabhi bachchon ne haath hilakar is nidar parivar ko dil se vida kiya."

## SHOT_152 | 00:25:10–00:25:20 | \[NARRATOR_SHOT\] | Nile aasman ke neeche vapsi ka safar

**Visible Cast:** NONE | **Off-Screen Voices:** NONE | **Location:** MOUNTAIN_ROAD_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_152.png` (`BOARD_38.png`, panel 4)
**Animation / Camera Spec:** Reusable SUV sprite (characters_animations/VEHICLES/suv_side/) OR sunlit pan on shots_160/SHOT_152.png.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Ab pahadon par koi kohra yaa dar nahin tha. Nile saaph aasman ke neeche unki gaadi khushiyon aur jit ki yaden samete pahadi raaston se neeche utarane lagi."

## SHOT_153 | 00:25:20–00:25:30 | \[ANIMATED_SHOT\] | Gaadi mein hansi-mazak aur jalebiyan

**Visible Cast:** KAKA, ROHIT, PRIYA, AARAV, BUNTY, PAPPU | **Off-Screen Voices:** NONE | **Location:** SUV_INTERIOR | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_153.png` (`BOARD_39.png`, panel 1)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/talking_closeup/, characters_animations/PRIYA/talking_closeup/.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
KAKA (0.3s–4.9s): "Arre, abhi toh hamare romanch ka safar shuroo hi huaa hai! Kya tum sab agli manzil dekhna chahte ho?"
AARAV (5.2s–9.4s): "Haan Kaka! Bataie naa, ab hum kahan jaa rahe hain?"

## SHOT_154 | 00:25:30–00:25:40 | \[NARRATOR_SHOT\] | Kaka ne khola rahasyamayi samudri naksha

**Visible Cast:** KAKA, AARAV | **Off-Screen Voices:** ROHIT | **Location:** SUV_INTERIOR | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_154.png` (`BOARD_39.png`, panel 2)
**Animation / Camera Spec:** Close-up zoom on shots_160/SHOT_154.png showing 'Kaali Lehron Ka Lighthouse'.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Kaka ne muskurate hue apne jhole se ek purana samudri naksha nikala. Us par ek sunsan taapoo aur toote hue Lighthouse ki tasveer bani thi — kaali laharon ka shaapit Lighthouse."

## SHOT_155 | 00:25:40–00:25:50 | \[ANIMATED_SHOT\] | Samundar ka naam sunte hi Pappu ka laaiph jaiket!

**Visible Cast:** BUNTY, PAPPU, PRIYA | **Off-Screen Voices:** KAKA | **Location:** SUV_INTERIOR_BACK | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_155.png` (`BOARD_39.png`, panel 3)
**Animation / Camera Spec:** characters_animations/PAPPU/comedy_scare/ (orange life jacket pose), characters_animations/PRIYA/action/.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
PAPPU (0.3s–4.9s): "Samundar?! Mujhe tairna nahin aata bhai! Main abhi gaadi mein hi apni laaiph jaiket pahan leta hoon!"
PRIYA (5.2s–9.4s): "Hahaha! Pappu bhaiya, abhi toh samundar saikdon kilomitar door hai!"

## SHOT_156 | 00:25:50–00:26:00 | \[NARRATOR_SHOT\] | Agle Episode ki jhalak — kaali laharon ka toofan

**Visible Cast:** NONE | **Off-Screen Voices:** KAKA | **Location:** TEASER_LIGHTHOUSE_NIGHT | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_156.png` (`BOARD_39.png`, panel 4)
**Animation / Camera Spec:** Dramatic zoom on shots_160/SHOT_156.png; lightning flash + crashing ocean waves SFX.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Kahate hain amavasya ki raat us sunsan taapoo par kaali laharon ke bich se ek bhayanak bhootiya jahaz aur kankal kaptan nikalata hai... Jahan pahunchane waale ki naav gaayab ho jaati hai!"

## SHOT_157 | 00:26:00–00:26:10 | \[ANIMATED_SHOT\] | Kaka ki darshakon ko vidaee aur aankh marna

**Visible Cast:** KAKA, AARAV | **Off-Screen Voices:** NONE | **Location:** SUV_INTERIOR | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_157.png` (`BOARD_40.png`, panel 1)
**Animation / Camera Spec:** characters_animations/GOVIND_KAKA/govinda_comedy/, characters_animations/AARAV/investigate_action/.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
KAKA (0.3s–5.6s): "Toh taiyar raho doston! Agle Episode mein milte hain samundar ke toofan aur kankal kaptan ke saath!"
AARAV (5.9s–9.4s): "Baay-baay doston! Bahut maza aane waala hai!"

## SHOT_158 | 00:26:10–00:26:20 | \[NARRATOR_SHOT\] | Naye safar ki or badhati gaadi

**Visible Cast:** NONE | **Off-Screen Voices:** NONE | **Location:** MOUNTAIN_ROAD_DAY | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_158.png` (`BOARD_40.png`, panel 2)
**Animation / Camera Spec:** Sweeping crane zoom-out on shots_160/SHOT_158.png; upbeat adventurous folk-fusion outro music.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.2s–9.5s): "Sooraj ki sunahari kirnon ke bich Govind Kaka aur unka nidar parivar ek naye rahasya aur naye romanch ki or badh chala tha."

## SHOT_159 | 00:26:20–00:26:30 | \[ANIMATED_SHOT\] | Episode 1 samaapt — sandesh aur subscribe

**Visible Cast:** KAKA, AARAV | **Off-Screen Voices:** NONE | **Location:** END_CARD_GRAPHIC | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_159.png` (`BOARD_40.png`, panel 3)
**Animation / Camera Spec:** Clean YouTube end-card shots_160/SHOT_159.png + animated sparkle.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
KAKA (0.3s–9.4s): "Doston, agar aapko kaale kuen ki yeh kahani aur hamari comedy pasand aaee, toh video ko like karen aur channel ko subscribe karana bilkul na bhoolen!"

## SHOT_160 | 00:26:30–00:26:40 | \[NARRATOR_SHOT\] | Agla Episode 2 — kaali laharon ka shaapit Lighthouse

**Visible Cast:** NONE | **Off-Screen Voices:** NONE | **Location:** END_CARD_EP2 | **Wardrobe:** W01 locked
**Image Reference:** `shots_160/SHOT_160.png` (`BOARD_40.png`, panel 4)
**Animation / Camera Spec:** Moody animated title card shots_160/SHOT_160.png + thunder sting + fade to black.

**Hinglish Voiceover / Dialogue (100% Natural Hinglish):**
NARRATOR (0.3s–9.4s): "Agle Episode mein dekhna na bhoolen — kaali laharon ka shaapit Lighthouse!"
