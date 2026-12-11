# Sanatan Dharm automation notes
- Channel: Sanatan Dharm (bhakti Shorts, Hinglish/Hindi), 3/day.
- Retention data so far: emotional character stories best (Kunti 55.7%), fact/trivia weakest (33%). Keep 45-55s, question hook in first 2s, loop ending.
- Queue: meta/queue.json (status pending -> uploaded). upload.py schedules private+publishAt.

## Video quality pipeline (13 Nov)
- Old renders: 720x1280 @ ~2 Mbps (too soft). New: `scripts/enhance.sh in.mp4 plan.json out.mp4` = effects pass at 1080x1920 (Hindi-safe fonts) + CRF16 slow encode + loudnorm.
- Skills kept in `tools/faceless-shorts` (English, 3D, needs GPU - reference only) and `tools/video-effects` (51 effects, patched for Devanagari via Hind-Bold).
- Known: huge-strike with long Hindi words gets clipped; use backdrop-word or short words. led-sign unreadable in Hindi.

## Paper-Cut engine (for daily automatic runs)
- engine/paper_engine.tgz = complete project template (index.html, tools/capture.mjs + mix.py, src/core incl. paper.js with posters/glassChip/sticker/glitch/petals, fonts, audio/flute.wav). Needs ~/fs setup (narayan-road-carriers-shorts skill: setup.sh installs Chrome/ffmpeg/Kokoro).
- engine/build_example.py shows how 3 projects were generated (script.json + src/shots.js from a lines table: hindi, english CAPS, poster kind, main pose, second pose, sticker). New posters = add entries to ART in src/core/paper.js.
- Pipeline: extract tgz into ~/faceless-shorts/<name>; voice.py; narration filter chain; words.py; capture check/cues; mix.py; sheet; FPS=30 video; ffmpeg crf23 loudnorm -14; copy to videos/NN_name.mp4; add entries to meta/queue.json (status pending, publish_at 13:00/18:00/21:00 IST); git push (upload.yml does the rest).
- meta/stats.trigger push -> stats.yml writes meta/stats.json (channel + per-video views/likes/comments).
- Each video < 58 s. Facts: "manyata ke anusaar". Latest ids: 15 Tirupati, 16 Kashi, 17 Nimbu-mirchi.

## Studio data lessons (16 Nov, from Aditya's YouTube Studio)
- ~95% of traffic is the Shorts feed; ~2,000 unique viewers; channel started 10 Nov.
- "Stayed to watch" decides views. Best: Kunti ne Krishna se dukh kyun manga (EFjLzrWu48c): 64% stayed, 55% avg viewed, 1,650+ views = emotional character question + motivation payoff.
- Weak: Kharna videos ~42% stayed (58% swiped at start) even though first-hour views were high. Plain ritual-fact explainers lose people; story/emotion wins.
- Rules for every new video: first frame + first spoken line must be a curiosity/emotional question with the character/story (no intro, no pause); pick emotional mythology stories (Krishna/Kunti type, Vrinda, Sakshi Gopal) over fact lists for at least 1 of 3 daily slots; fast pacing, avg viewed target 70%+. Studio data lags 24-48 h, judge a video only after 48 h.
- Paper-Cut videos 15-17 (16 Nov) have no retention data yet: compare their stayed-to-watch against Kunti (64%) and Kharna (42%) once Studio shows it.
- 17 Nov stats (subs 4, channel 5.7k views): Kharna Kya Hai 1,255 views and Mangalwar chicken 899 were best; Kharna Kheer 707, Chhathi Maiya 421; Chhath sandhya/prasad/doobta suraj only 45-115 (curve flat after Kharna). Paper-Cut 15-17 (<24 h): Tirupati 44, Kashi 90, Nimbu-mirchi 12, too early to judge.
- Subs stay ~4 despite 5.7k views: need a character-story hook + subscribe voice CTA mid-video; Bharat Yatra / Driver episodes still unproven.
- 17 Nov batch: story Vrinda-Shaligram (18), Bharat Yatra EP3 Puri (19), Driver #3 nariyal (20). New posters in src/paper.js: shaligram, tulsi, sword, coconut, rath, pinOD. Compare stayed-to-watch after 48 h (19 Nov).

## STYLE CHANGE 17 Nov (Aditya, explicit): NO MORE brown paper-cut. Use the painted "Kahani" character renderer that made Jatayu/Kunti
- Aditya said views are not coming and wants the Jatayu/Kunti type of editing (painted scenes, big rigged characters, lit scenes, captions at bottom). Brown Paper-Cut template is retired (engine/paper_engine.tgz kept only for reference).
- Renderer: engine/painted/ (copy of /home/claude/sd: render.py, render2.py, kit.py, rig.py, bgs.py, music2.py, scripts.py STORIES, story_*.py). Run: python render2.py <storyname> (needs tts audio out/<name>_audio.wav from mk_tts.py, Kokoro voice hm_omega), then ffmpeg 1080x1920 crf 20 loudnorm -14.
- Already rendered/posted in this style: jatayu, kevat, kunti, gandhari (01-04), chhathi, doobta, karna, kharna, kheer, nirjala (05-10), vidur (21, kele ka chhilka), hanuman (22, sindoor), ekadashi (23, chawal).
- Unposted paper-cut videos 18 Vrinda (21 Nov 13:00 - Tulsi Vivah), 19 Puri (22 Nov 13:00), 20 nariyal (22 Nov 18:00) were rescheduled; do not make more paper-cut videos.
- 17 Nov (Aditya): the Ekadashi-chawal video editing (painted renderer, 23_ekadashi_chawal) is the approved look; keep exactly this editing for all future videos.

## EFFECTS PASS (MANDATORY from 18 Nov, Aditya: "editing strong, chahe kuch ho jaye")
After render2.py gives the 720p video, run the effects pass BEFORE the final encode, 4-6 effects per video, each 1.5-3.5 s, on key words (hook, twist, emotional payoff, CTA/question):
  pip install mediapipe opencv-python numpy (if missing); plan.json = {"effects":[{"fx":"lean-in","start":0.2,"end":1.6,"zoom":1.3}, ...]}
  check stills first: python3 tools/video-effects/scripts/fx.py --plan plan.json in.mp4 check.png --still t1,t2,...  (LOOK at the PNGs)
  render + final encode: sh scripts/enhance.sh in720.mp4 plan.json videos/NN_name.mp4   (1080p, crf 16, loudnorm)
Tested 17 Nov on the cartoon Vidur video (stills OK): lean-in (hook punch-in), backdrop-word (giant gold Hindi word behind character, e.g. "भाव"; keep it 1-2 short words), glitter-spotlight (dark room + golden rays + sparkles = great for the emotional payoff; its gold word showed boxes for Devanagari, so omit text= or check the still), slow-push, moody/warm grades, rabbit-hole / dot-reveal (scene transitions), crayon-write, huge-strike, reject-stamp, countdown, tape-label.
DO NOT USE effects that show another creator's branding or fake profiles: comment-box ("vibha.in.progress"), glass-widgets ("Edited by Claude" pill), tap/follow with handles, pastel-word profile card, profile-wall, place-in-grid, phone-fan. led-sign is unreadable in Hindi.
Face-based effects (locked-on, orbit) are for real faces; on cartoons only use the list above.
Plan per video: hook = lean-in; mid-story twist = backdrop-word with the key word; payoff = glitter-spotlight; last line = slow-push; one grade for the whole video. Never let a effect cover the bottom captions.
- 17 Nov 08:32 Aditya after seeing the 15 s effects sample: not impressed, said "jaise tum maan rahe ho vahi chalne do". So the effects pass is OPTIONAL: use an effect only when its still looks clearly good (lean-in on the hook, backdrop-word); the approved base look stays the Ekadashi-style painted render. Do not add effects just to hit a count.

## 17 Nov 15:38 - decision from Aditya
- Puppet / Madhubani / 3D-character experiments are DROPPED. Keep making daily videos with the painted engine (engine/painted) exactly as before.
- Queue already covers up to tomorrow; no extra videos needed today. Daily 07:23 IST engine continues unchanged.

## 17 Nov 17:11 - SHADOW PUPPET STYLE is now the ONLY style (Aditya approved the 16 s trial: "yahi chahiye tha")
- All Sanatan Dharm videos from 18 Nov: engine/shadow (read engine/shadow/GUIDE.md). Painted engine + paper-cut + puppet-photo + 3D experiments are retired (the earlier 15:38 note about the painted engine is superseded).
- Audio deeper + clearer (sfx.py bed/duck/-14 LUFS), 60 fps video, hook in 2 s, new picture every 2-4 s.
- Aditya wants real analysis before making content (own stats + competitor titles/hashtags/tags). Competitor insight for "hanuman seena": top Shorts titles use the phrase "हनुमान जी ने सीना क्यों चीरा" + #shorts #hanuman #hanumanji #ramayan #bhakti #jaishreeram #bajrangbali; top video 28M views, 54 s.
- Do NOT make extra videos on 17 Nov; production starts with the 18 Nov 07:23 run.
- 18 Nov stats (subs 7, channel 6.1k views, 22 videos): Hanuman seena (shadow style trial, first fast-hook video, 17 Nov 14:36) = 583 views / 21 likes in ~17 h, the best fresh video since Kharna (1,277); Hanuman sindoor 291 / 10 likes; Vidur 43, Ekadashi 85 (painted, Hindi fact hooks). Subs 4 -> 7 in a day. Fast question hook on a Hanuman topic with a known high-demand title phrase beats ritual facts ~2-7x at the same age.
- Paper-cut 15-17 after 48 h: Tirupati 49, Kashi 110, Nimbu-mirchi 98 views (0-2 likes) = weak; confirms retire. Studio retention not available from the API, only views/likes.
- 18 Nov topic choice (why): Ganesh-Tulsi (Tulsi Vivah week, Drik: Tulsi Vivah Sat 21 Nov 2026, Dwadashi 21 Nov 06:31 - 22 Nov 04:56; Dev Uthani Ekadashi Fri 20 Nov per other sources), Sakshi Gopal (promise + miracle + "do not look back" twist, 1.85M-view story), Tripurari/Dev Diwali (Kartik Purnima Tue 24 Nov, Tripurasur one-arrow story). All three are emotional/mythic stories with a hook question, not ritual lists.
- Shadow engine lessons 18 Nov: spoken Hindi at Kokoro speed 0.88 is ~12 chars/s: 10-12 lines overshoot 58 s, so mk_tts.py now reads env SPD (default 1.0; use 1.1 if a script is long). Keep scripts to 10 lines. Generic profile puppet fig() in src/puppets2.js (hats crown/feather/jata/ganesh/shikha/bun/asur, items staff/flute/trident/bow/chakra/pot/tulsi/diya) + src/frame2.js reel driver (story file only defines STY = hook, hl, payoff, scenes[]); build_story.py includes both automatically. node render.mjs <name> events writes data/<name>.events.json.

## 18 Nov 08:40 - two parallel sessions collided (Aditya chat session + the 07:23 cloud run both made Ganesh-Tulsi and Sakshi Gopal). Cloud run's versions (25/26/27) are the ones queued. The chat session's extra video "28_vishnu_neend" (Vishnu 4 months sleep, new puppets in engine/shadow/src/puppets_gods.js + src/reel.js, built with build_story_gods.py) is queued for 19 Nov 13:00 (Dev Uthani is Fri 20 Nov). comic15 (Hanuman eats the sun, funny voice hm_psi speed 1.12, 17 Nov) is only a trial, not queued. Do not remake topics already in queue.json.

## 18 Nov 08:35 - NEW SLOT RULE from Aditya: 6-hour gap between videos. Slots IST: 07:00, 13:00, 19:00. Daily 07:23 run makes 3 videos for 13:00 and 19:00 today and 07:00 tomorrow. Aditya wants videos published without asking him. Rescheduled: Vishnu 18 Nov 19:00, Sakshi 19 Nov 07:00, Nariyal 22 Nov 19:00, Tripurari 23 Nov 19:00 (before Dev Diwali 24 Nov). Descriptions footer now "सुबह 7 | दोपहर 1 | शाम 7".

## 18 Nov 12:40 - NEW DEFAULT STYLE: "2D cut-out" (Aditya: "Maza aa gaya, ab aisi hi editing karni hai")
- Template: engine/shadow/stories/shabri30.js (build with build_story_gods.py <name>, full 1080x1920 canvas drawn directly; window.seek/DURATION/READY defined in the story file). Reusable: zface(), zbody() (characters), zsky/ztrees/zhut/zground backgrounds, zmotes/zpetals particles, zbasket/zber props, zframe() scene list with 0.28 s cross-dissolve, vignette + warm grade, Hindi captions with gold accent words auto-split from tts json, hook text top for first 4 s.
- Look rules: big emotional close-up face in the first 4 s (blink + tear), then a new scene every 3-6 s (wide, close-up, hands/props, split shots), parallax trees, dust/fireflies, glow, petals, cross-dissolves, slow zoom, warm/cool colour contrast, hooked Hindi question text top, captions bottom.
- Length ~30 s (TTS speed 1.08 hm_omega, 7 lines). Audio via mkev_gods.py + sfx.py (boom at 0, shimmer on beats, gong on payoff). Render FPS=60 (~7 min), mux with ffmpeg.
- Characters are ORIGINAL designs (do not copy other creators' characters). RAM/LAK/SH presets exist; add new characters as presets (skin, cloth, cloth2, head{hair,hc,crown,tilak,...}).
- 29_shabari_ber queued 19 Nov 13:00. Shadow-puppet style remains available for dark/epic stories only.

## 18 Nov — anime.js adopted
engine/shadow/lib/anime.umd.min.js (MIT) embedded by build_story_gods.py when story uses `anime`; timelines seeked per frame (deterministic). Used in sudama30 for zoom punch, run overshoot, palace spring, flash. Voice fades 30ms at cuts idea from video-use. VoiceStudio not used.

## 19 Nov (07:23 IST run) — analysis + 3 cut-out videos
- Slots 19 Nov 07/13/19 were already filled (26 Sakshi, 29 Shabari, 30 Sudama), so this run filled 20 Nov 07:00 / 13:00 / 19:00: 31 Bhishma (arrow bed, Bhishma Panchak starts 20 Nov), 32 Karna kavach-daan, 33 Vishnu eye-lotus for Shiva (Vaikuntha Chaturdashi week, 23 Nov). Dev Uthani already covered by 28 Vishnu-neend.
- Stats at 06:30 IST were still the 18 Nov snapshot (6,133 views, 7 subs): Kharna 1,277, Mangalwar 900, Hanuman seena 583 / 21 likes (3.6% likes, best story), painted Vidur 43 / Ekadashi 85, paper-cut Tirupati/Kashi/Nimbu 49/110/98. Shabari (first cut-out) / Sudama had not published yet, so style comparison is pending: judge them on 21 Nov.
- Lesson: "क्यों + well-known character + sacrifice" titles; story likes 3-4% vs vidhi/fact 0.5-2% in the data. vidIQ credits are 0, WebSearch only returns titles (no view counts) so competitor pull is directional.
- Lesson (production): Kokoro hm_omega at speed 1.08 = about 12 chars/s incl. gaps; 7 lines x ~52 chars = 370 chars = 32 s. 480 chars gave 40 s: keep lines <= 55 chars.
- Engine: engine/shadow/gen.py builds stories/<name>.js from parts/lib.js (+ parts/extra.js: zbeard, zeye3, zmoon, zfeather, zarrow, zlotus, zchakra, zshivling, zrays, ztxt) + parts/<name>.js (characters + 7 scenes) + parts/common.js (captions/hook, placeholders from parts/<name>.json). zface has an `o.post(c,r)` callback for beards/third eye/feather. TTS scripts: ~/sd/scripts.py copy in engine/painted/scripts_19nov.py.

## 19 Nov (chat, 'Analysis + aaj ki videos') — filled 21 Nov 07:00/19:00 and 22 Nov 07:00 with 34 Lakshman-neend, 35 Ekalavya, 36 Hanuman-Sanjeevani. New scene helper: T/U/SCN (scene times auto from HT.lines) in parts/<name>.js. Stats 19 Nov 08:30: 7 subs, 7,135 views; Kharna 1,277 best; Shabari/Sudama just published. Free slots after this: 22 Nov 13:00 is taken (20?), check queue before next run. TTS scripts for new stories live in /home/claude/sd/scripts_new.py (copy in engine/painted/).
- 19 Nov 09:00 Hanuman preset (HAN in parts/sanjeevani30.js): vanar face via zface o.pre/o.post (muzzle, pointed ears, brow ridge) + zbody o.back (tail). Reuse for all Hanuman videos.
- 19 Nov 09:20 nudge upload

## 20 Nov (07:23 IST run) — analysis + 3 cut-out videos (37 Ram Setu, 38 Gajendra, 39 Draupadi)
- Slots 20 Nov 07/13/19 and 21 Nov 07/13/19, 22 Nov 07/13/19, 23 Nov 19 were already filled, so this run filled the first free slots: 23 Nov 07:00 (37), 23 Nov 13:00 (38), 24 Nov 07:00 (39).
- Stats 20 Nov 07:30 IST (7 subs, 7,997 views, 30 videos on channel): Kharna 1,277 / 41 likes still #1; Mangalwar chicken 897; Hanuman seena (shadow) 878 / 38 likes (4.3%) = best story; Hanuman sindoor 379 / 26 (6.9% likes); painted Ekadashi 292, Vishnu-neend (shadow) 129.
- First cut-out-style tests (~18-20 h old): Shabari 52 / 1 like, Sudama 33 / 0, Sakshi (shadow, 24 h) only 8. Compare: Hanuman seena had 583 at 17 h. So the cut-out look alone did NOT lift views yet; Hanuman/Ram titles with a famous "क्यों" question carry the views. Keep 2 of 3 daily videos on Hanuman/Ram/Krishna headline topics; Bhishma..Hanuman-Sanjeevani (31-36) not published yet or <24 h: judge on 22 Nov.
- Numeric lessons: (1) the 2 Hanuman story videos got 878 and 379 views (avg ~630) vs 6 other story videos (Vidur 52, Tulsi-Ganesh 45, Sakshi 8, Vishnu-neend 129, Shabari 52, Sudama 33; median ~50); (2) likes: seena 4.3%, sindoor 6.9%, Kharna 3.2% vs fact videos 1-2%; (3) subs stayed 7 over 2 days with 2.3k extra views, so views alone do not convert, the comment question is the only CTA we have; (4) these ages are 18-48 h, treat as directional.
- Competitor check (WebSearch titles only): Hanuman/Ram bhajan + shorts titles use "क्यों" + "#jaishreeram #ram #hanuman #shorts"; "Tod tod mani mala fek rahe Hanuman" and Draupadi pallu/Krishna ungli, Gajendra moksha are widely told lokkathas. vidIQ credits 0.
- Why topics: Ram Setu (Ram naam > Ram: stone floats/sinks twist, Ram+Hanuman = proven demand), Gajendra moksha (Kartik Purnima manyata, 24 Nov, animal + desperate call + Vishnu runs barefoot), Draupadi pallu (Krishna hook, payoff = chir-haran, original emotional story). Hanuman pearl-necklace was skipped (same as seena video 24).
- Engine: new parts/setu30.js, gajendra30.js, draupadi30.js (elephant eleFace/ele, croc, finger/hall/cloth helpers, sea/stone/splash). TTS in ~/sd needs `pip install kokoro-onnx` (system python works, no venv) and assets from github.com/thewh1teagle/kokoro-onnx releases model-files-v1.0 (curl with --cacert /root/.ccr/ca-bundle.crt).
- Ops lesson: do not `git checkout main` from a detached HEAD in the shared clone; I cloned fresh into /home/claude/w/sanatan-auto.

## 20 Nov (chat) — 40 Shiv Neelkanth (24 Nov 13:00), 41 Kunti-Karna (24 Nov 19:00), 42 Yashoda-Brahmand (25 Nov 07:00). Stats 20 Nov 08:50: 7,997 views, 7 subs. Next free slot: 25 Nov 13:00. Story scripts in engine/painted/scripts_new.py.

## 20 Nov 11:20 (chat) — 43 Ujjain Mahakal (Aditya's own "Ankahi Puran" style video, 77 s) added and published immediately on his request (publish_now). Not one of the 3 slot videos; slots unchanged.

## 21 Nov (07:23 IST run) — 45 Prahlad-Narasimha, 46 Matsya, 47 Kamdev (cut-out style)
- Free slots found (queue through 25 Nov 07:00): 25 Nov 13:00 (45), 25 Nov 19:00 (46), 26 Nov 07:00 (47). Next free: 26 Nov 13:00.
- Stats: after stats.trigger push + 90 s, meta/stats.json was still the 20 Nov snapshot (7,997 views, 7 subs, 30 videos; the stats workflow did not refresh in time), so no new numbers; Shabari 52 / 1 like and Sudama 33 / 0 remain the only cut-out data (judge 31-36 on 22 Nov). Numeric lessons carried: Hanuman stories avg ~630 views vs others median ~50; story likes 3-7% vs fact 1-2%; subs flat at 7.
- Competitor check (WebSearch, titles only, no counts): Prahlad/Narasimha is hot (Mahavatar Narsimha 2025 film explainers dominate results), Matsya has "क्यों लिया था विष्णु ने मछली अवतार #shorts" Shorts, Kamdev/third-eye articles top Hindi news results. Hooks copied: question + character + "क्यों/क्या".
- Why topics: Prahlad (child devotion + cruel father + shock reveal, film-driven demand), Matsya (Kartik Purnima link, tiny-to-huge visual), Kamdev (shock + Rati plea payoff, Shiva vein). All "lokkatha/manyata" labelled.
- Production: new parts prahlad30/matsya30/kamdev30 (nrFace lion face, pillar, fish, pot, fbow, fire, shv() Shiva with 3rd eye). TTS: ~/sd (kokoro assets from kokoro-onnx releases; scripts in engine/painted/scripts_21nov.py). Scripts at 27 s (about 300 chars) = slightly short of 28 s; use ~330 chars next time. engine/shadow/run1.sh <name> <videoname> '<extra events json>' does events+sfx+render+mux in one go (3 in parallel took ~4 min total).
- 21 Nov 07:40 IST ALERT: upload.yml and stats.yml fail since 20 Nov ~18:30 IST with google RefreshError invalid_grant "Token has been expired or revoked" (YouTube OAuth refresh token). Videos 37-42, 44-47 stay status pending until Aditya re-authorizes and updates the GitHub secret (not touched by Claude). Stats also stale (20 Nov snapshot).

## 22 Nov (07:23 IST run) — NO new videos made (pipeline blocked)
- upload.yml still fails (run #99, 22 Nov 00:33 UTC, same YouTube invalid_grant token error). 10 videos (37-42, 44-47) are pending; all slots through 26 Nov 07:00 are already filled. Building 3 more would only deepen an unpublishable backlog, so this run skipped production. Stats also stale (20 Nov snapshot).
- Next free slots once uploads work: 26 Nov 13:00, 26 Nov 19:00, 27 Nov 07:00. Needs Aditya: re-authorize YouTube OAuth and update the GitHub secret.

## 23 Nov (07:23 IST run) — NO new videos made (uploads still blocked)
- upload.yml run #107 (23 Nov 00:39 UTC) failed again; last success was 20 Nov. 10 videos (37-42, 44-47) are pending; 37 (23 Nov 07:00) is already overdue. Queue slots filled through 26 Nov 07:00, so making 3 more would deepen an unpublishable backlog. Stats still the 20 Nov snapshot (7,997 views, 7 subs).
- Needs Aditya: re-authorize YouTube OAuth and update the GitHub secret. Next free slots after fix: 26 Nov 13:00, 19:00, 27 Nov 07:00.

## 24 Nov (07:23 IST run) — NO new videos made (uploads still blocked)
- upload.yml run #115 (24 Nov 00:42 UTC) failed again (YouTube OAuth invalid_grant, last success 20 Nov). 10 videos (37-42, 44-47) pending; 37-40 (23 Nov 07:00 .. 24 Nov 13:00) are already overdue, so Dev Diwali/Kartik Purnima timing (38 Gajendra, 40 Neelkanth) is being missed. Queue slots filled through 26 Nov 07:00; more videos would only deepen the backlog.
- Needs Aditya: re-authorize YouTube OAuth and update the GitHub secret (Claude never touches secrets). Next free slots after fix: 26 Nov 13:00, 19:00, 27 Nov 07:00 (consider re-slotting overdue videos to publish soon).

## 24 Nov (manual, Aditya away) — Kumbh series started
- Aditya: daily detailed Haridwar Kumbh series, auto-upload, no permission. Built 48_kumbh_series_1 (engine parts/kumbh1_30.js; "Kumbh Series #1", facts: Haridwar Kumbh 14 Jan-20 Apr 2027 per mela admin; samudra manthan as lokmanyata). Re-slotted overdue 37-41,44 to 26 Nov 13:00 .. 28 Nov 07:00 so they don't flood when upload resumes. vidIQ can only publish to Narayan Road Carriers, NOT Sanatan Dharm. Still blocked by YT_REFRESH_TOKEN invalid_grant. Next Kumbh eps: Kumbh ke 4 sthan/Ganga snan महत्व, akhade & Naga sadhu, Amrit snan dates, Har ki Pauri, Mahakumbh vs Ardh.
- 24 Nov 10:15: Aditya asked for 2 more series. Built 49_jyotirling_somnath (Jyotirling Yatra #1, parts/jyot1_30) and 50_ramayan_jatayu (Ramayan ke Ankahe Patra #1, parts/jatayu1_30). Series now: Kumbh Series (#1=48), Jyotirling Yatra (#1=49), Ramayan ke Ankahe Patra (#1=50). Queue reslotted: 48 24 Nov 19:00, 49 25 Nov 07:00, 50 25 Nov 13:00, older pending (37-47) 25 Nov 19:00 .. 28 Nov 19:00. Next free slot 29 Nov 07:00. Next eps: Kumbh #2, Jyotirling #2 Mallikarjun/Nageshwar..., Ankahe Patra #2 Shabari? (done) -> Sampati/Urmila/Kumbhkaran.

## 25 Nov (07:23 IST run) — NO new videos made (uploads still blocked)
- upload.yml run #125 (25 Nov 00:46 UTC) failed again (last success 20 Nov; 5 days). 13 videos pending (37-42, 44-50); 48 (24 Nov 19:00) and 49 (25 Nov 07:00) already overdue. Queue filled through 28 Nov 19:00, so more videos would deepen an unpublishable backlog. Stats still the 20 Nov snapshot.
- Needs Aditya: re-authorize YouTube OAuth and update the GitHub secret YT_REFRESH_TOKEN. Next free slots after fix: 29 Nov 07:00, 13:00, 19:00.

## 26 Nov (07:23 IST run) — NO new videos made (uploads still blocked, day 6)
- upload.yml run #133 (26 Nov 00:46 UTC) and stats run #10 (01:54 UTC) failed; upload log: invalid_grant "Token has been expired or revoked". Stats still the 20 Nov snapshot (7,997 views, 7 subs, 30 videos).
- Today's slots (26 Nov 13:00, 19:00, 27 Nov 07:00) are already filled by pending videos, so nothing new needed. 13 videos pending.
- Re-slotted overdue 48,49,50,42,45 to 29 Nov 07:00 .. 30 Nov 13:00 (avoid flood on re-auth). Next free slot: 30 Nov 19:00.
- Windsor YouTube connector is linked to Narayan Road Carriers, not this channel.

## 26 Nov (Claude, laptop browser route) — uploads WITHOUT the GitHub token
- Aditya uploaded 46-50 manually (Kumbh/Somnath/Jatayu published, Matsya+Kamdev scheduled 26 Nov). Claude then uploaded + scheduled 37-42, 44, 45 via the Claude desktop built-in browser in YouTube Studio (channel Hindutvasanatandharmkatha, id UCdepssIO3MpIyJvnakk42MA; signed-in in the browser pane). Slots: 27 Nov 07/13/19 (44, 37, 38), 28 Nov 07/13/19 (45, 39, 40), 29 Nov 07/13 (41, 42). Queue marked uploaded (video_id manual-*) so GitHub never double-uploads.
- METHOD (works, needs laptop on + Claude app open + browser access to studio.youtube.com): Browser pane javascript_tool: click #upload-icon, fetch the mp4 from raw.githubusercontent.com (repo is public), put into input[type=file] via DataTransfer + change event, fill #title-textarea/#description-textarea #textbox with execCommand insertText, click [name=VIDEO_MADE_FOR_KIDS_NOT_MFK], #toggle-button then tags (#tags-container #text-input, comma-separated, blur), #next-button x3, #second-container-expand-button, set time input then date via calendar popup click, #done-button, accept the prechecks dialog. One video per javascript call (45 s limit). Stale Matsya DRAFT duplicate exists in Studio (harmless).
- Next free slot: 29 Nov 19:00. Token (YT_REFRESH_TOKEN) still invalid; GitHub upload.yml stays failing until Aditya refreshes it, so use the browser route.

## 26 Nov (Claude, chat) — 1 week stocked
- Aditya: "4-5 din ya 1 hafte ke videos banao, pehle se schedule, per day 3". Built videos 51-65 with new generator engine/shadow/mkparts.py + specs1.py (spec-driven scenes) + pipe1.sh (gen->sfx->render->mux). Series: Ankahe Patra #2-6 (Sampati, Urmila, Kumbhkaran, Trijata, Angad), Kumbh #2-6 (4 sthan, akhade/Naga, Har ki Pauri, snan dates 6 Mar/8 Mar/14 Apr per Akhara Parishad, first-timer tips), Jyotirling #2-6 (Mallikarjun, Omkareshwar, Kedarnath, Kashi, Trimbakeshwar).
- All 15 uploaded + scheduled via Studio browser route (29 Nov 19:00 .. 4 Dec 13:00, 07/13/19 IST; order per day Kumbh 07, Jyotirling 13, Ankahe Patra 19). queue.json marked uploaded (manual-studio). Verified in Studio list. Method addition: calendar day can be clicked via JS (ytcp-scrollable-calendar span.calendar-day nth match per month); set date BEFORE time; coordinate click resets time.
- NEXT FREE SLOT: 4 Dec 19:00. Next eps: Kumbh #7+ (Mahakumbh vs Ardh, Naga sadhu diksha, Ganga aarti), Jyotirling #7-12 (Bhimashankar, Vaidyanath, Nageshwar, Rameshwaram, Grishneshwar, Mahakaleshwar), Ankahe Patra #7+ (Vibhishan, Mandodari, Jambavan, Sumitra, Sabri-done).

## 27 Nov (07:23 IST run) — 66 Vibhishan, 67 Kumbh vs Ardhkumbh, 68 Bhimashankar
- Slots: 66 4 Dec 19:00, 67 5 Dec 07:00, 68 5 Dec 13:00 (status pending). Next free slot: 5 Dec 19:00.
- Upload: YT token still invalid_grant (stats run #11 failed). upload.yml shows "success" only because nothing pending was due; it is NOT fixed. 66-68 need the Studio browser route before 4 Dec 19:00 IST.
- Lessons (20 Nov snapshot, only data available): (1) "क्यों" titles median 112 views (n=18) vs 121 without (n=6): topic matters more than the word; (2) Hanuman stories 878 and 379 views vs ~120 median: put a Hanuman hook in series episodes where honest; (3) 7 subs on 7,997 views (<0.1%): keep a comment CTA in every video.
- Fact note: Haridwar 2027 is an Ardh Kumbh (last Purna Kumbh 2021), celebrated on Purna Kumbh scale per CM Dhami. Word series copy accordingly.
- Engine: specs2.py added (new specs go there), presets vib/bhm/rav10 in mkparts.py, watermark now HINDUTVA SANATAN DHARM KATHA. Fresh container: pip install kokoro-onnx soundfile, assets in ~/sd/assets, mk_tts.py written to ~/sd reading scripts_new.STORIES2, `npm i` in engine/shadow, then run1.sh <name> <NN_name> '<events>' (needs ~/sd/venv/bin/python only for pipe1.sh).

## 28 Nov (07:23 IST run) — 69 Jambavan, 70 Har ki Pauri aarti, 71 Vaidyanath
- Slots: 69 5 Dec 19:00, 70 6 Dec 07:00, 71 6 Dec 13:00 (pending). Next free slot: 6 Dec 19:00.
- Upload: YT token not retried by hand; upload.yml "success" only because nothing pending is due within 48 h. 66-71 need the Studio browser route; first deadline 4 Dec 19:00 IST.
- Lessons: (1) own data stale 8 days (7,997 views, 7 subs): no retention conclusions until a fresh export; (2) Hanuman videos 878 and 379 views vs ~120 median, so ep 69 leads with Hanuman; compare it with 66-68 after 5 Dec; (3) 6 videos pending, 8+ days of schedule filled.
- Engine: mkparts.py now has jam/gwl characters, kinds 'aarti' and 'grow'. Fresh container: render needs CHROME=/opt/pw-browsers/chromium-*/chrome-linux64/chrome; run1.sh calls system python3 for sfx.py, so pip install soundfile numpy there first (or run sfx.py with ~/sd/venv/bin/python); mkdir engine/shadow/out. mk_tts.py supports a "show" map (caption digits vs spoken words).

## 29 Nov (07:23 IST run) — 72 Mandodari, 73 Mansa/Chandi Devi, 74 Nageshwar
- Slots: 72 6 Dec 19:00, 73 7 Dec 07:00, 74 7 Dec 13:00 (pending). Next free slot: 7 Dec 19:00. Pending now: 66-74 (9 videos).
- Upload: not retried. upload.yml run #162 "success" only because nothing pending is due within 48 h. 66 (4 Dec 19:00) enters the 48 h window on 2 Dec 19:00; schedule 66-74 by the Studio browser route before 4 Dec.
- Lessons (20 Nov snapshot, nothing newer): (1) top 5 videos = 4,199 of 6,382 listed views (66%): a few strong topics carry the channel; (2) median video 58.5 views; (3) 205 likes and 0 comments across 32 listed videos: comment CTAs have not produced comments yet, so try either/or questions in pinned comments (used on 72).
- Check before repeating Kumbh topics: Brahma Kund (#4) and Ganga aarti (#8) are done. Next ideas: Daksheshwar/Kankhal, Maya Devi, Kumbh ke niyam; Jyotirling #10 Rameshwaram; Ankahe Patra #10 Sumitra.
- Festival slots to cover soon: Vivah Panchami and Gita Jayanti (December; verify dates on Drik before making).

## 30 Nov (07:23 IST run) — 75 Sumitra, 76 Daksheshwar Kankhal, 77 Rameshwaram + weekly report
- Slots: 75 7 Dec 19:00, 76 8 Dec 07:00, 77 8 Dec 13:00. Next free slot: 8 Dec 19:00. Pending: 66-77 (12).
- Upload: YT token still invalid_grant (stats run #14). Not retried; 66-77 need the Studio browser route, first deadline 4 Dec 19:00 IST.
- Lessons (20 Nov snapshot, nothing newer): (1) best video 1,277 views vs median 58.5, about 22x; (2) Hanuman seena 878 views / 38 likes = 4.3%, so ep 77 leads with Hanuman; (3) 10 days without fresh stats: no retention conclusions.
- Dates for episodes: Vivah Panchami 14 Dec, Gita Jayanti 20 Dec 2026 (panchangbodh.com). Make them early enough for those slots (next free slot is already 8 Dec 19:00).
- Engine: specs3.py added; mkparts.py has presets sum/sita/dak/lak2 and kinds yagya, goat, sand, tail, twoling. Fresh container: write /root/sd (assets + mk_tts.py importing scripts_new.STORIES2).

## 1 Dec (07:23 IST run) — 78 Tara, 79 Bhimgoda, 80 Grishneshwar
- Slots: 78 8 Dec 19:00, 79 9 Dec 07:00, 80 9 Dec 13:00. Next free slot: 9 Dec 19:00. Pending: 66-80 (15).
- Upload: token still invalid (stats run #15 failed; upload.yml "success" only because nothing pending is due). Not retried. Studio browser route needed; 66 is due 4 Dec 19:00 IST.
- Lessons: (1) own data 11 days stale; (2) 200+ view videos (n=8) 3.3% likes vs 2.8% under 200 (n=24): likes barely separate winners, wait for retention data; (3) 15 pending videos = 5 days of publishing at risk of piling up if the laptop session does not happen.
- Fact: sources differ on 3 vs 4 Amrit Snan (20 Apr). Avoid stating a count in new videos.
- Engine: specs4.py; mkparts.py presets tara/bali/sugr/bhimp/ghu/sude/boy, kinds kund and pond. Fresh container: /root/sd needs assets + mk_tts.py (from scripts_new.STORIES2); run test frames after `mkdir out`, CHROME=/opt/pw-browsers/chromium-*/chrome-linux64/chrome.

## 2 Dec (07:23 IST run) — 81 Kevat, 82 Mayapuri, 83 Mahakal (Shrikar)
- Slots: 81 9 Dec 19:00, 82 10 Dec 07:00, 83 10 Dec 13:00 (pending). Next free slot: 10 Dec 19:00. Pending: 66-83 (18). 66 due 4 Dec 19:00 IST.
- Upload: not retried; YT token still invalid_grant (last known). 66-83 need the Studio browser route in the laptop chat session before 4 Dec 19:00.
- Lessons: (1) own data 12 days stale (7,997 views, 7 subs); (2) Hindi Ramayan Shorts use shock/secret hooks ("होश उड़ जाएंगे", "Secret of..."), Kevat prasang results are long-form so a Short has little competition; (3) 18 videos queued = 6 days; Vivah Panchami (14 Dec) video must be made in the 5-6 Dec runs to hit the right slot.
- Engine: specs5.py, preset kev in mkparts.py. Fresh container: pip install kokoro-onnx soundfile numpy; curl kokoro-v1.0.onnx + voices-v1.0.bin from github thewh1teagle/kokoro-onnx releases model-files-v1.0 into /root/sd/assets; /root/sd/mk_tts.py (reads scripts_new.STORIES2, writes /root/sd/tts and engine/shadow/data); npm i + mkdir out; run1.sh in background (3 parallel render ~8 min, tool call limit 2 min so use sleep polling).

## 3 Dec (07:23 IST run) — 84 Ahilya, 85 Sapt Sarovar, 86 Jyotirling origin (Lingodbhava)
- Slots: 84 10 Dec 19:00, 85 11 Dec 07:00, 86 11 Dec 13:00 (pending). Next free slot: 11 Dec 19:00. Pending: 66-86 (21). 66 due 4 Dec 19:00 IST.
- Upload: not retried; token still invalid_grant (last known). 66-86 need the Studio browser route in the laptop chat session before 4 Dec 19:00.
- Lessons (20 Nov snapshot only, own data 13 days stale, vidIQ 0 credits, Windsor = other channel): (1) top 5 videos = 66% of views, so keep testing varied topics; (2) all 12 jyotirlingas done, Jyotirling series now uses concept episodes (#13 jyotir origin; next: Arudra, Kedarnath-Pandav, Somnath rebuilding, Shivratri); (3) web search for competitor view counts returns no numbers, only hook patterns (shock/secret/question).
- Engine: specs6.py + preset ahi. Fresh container: pip install kokoro-onnx soundfile numpy; download model files to /root/sd/assets; /root/sd/mk_tts.py (reads painted/scripts_new.STORIES2, 'show' map for captions, writes /root/sd/tts and shadow/data/<n>.json); npm i; mkdir out; run mkparts.py/gen.py/build_story_gods.py then run1.sh with CHROME set, 3 in parallel ~9 min.
- Festival: Vivah Panchami 14 Dec, Gita Jayanti 20 Dec: reslot or make for those days in 5-8 Dec runs.

## 3 Dec (Claude, chat) — real-footage Shorts + queue shift
- Aditya asked for 3 real-footage Shorts (Pexels clips + ElevenLabs Pavan voice, watermark HINDUTVA SANATAN DHARM KATHA): 87 Bahiyan, 88 Kalpvas, 89 Har Ki Pauri. Uploaded via Studio browser route (raw.githubusercontent fetch + DataTransfer), scheduled 3 Dec 14:00/17:00/20:00 IST.
- All later items shifted +1 day: 62 Kashi 4 Dec 13:00, 63 Angad 4 Dec 19:00, 64 Kumbh tips 5 Dec 07:00, 65 Trimbak 5 Dec 13:00 (changed in Studio); pending 66+ publish_at +1 day in queue (66 Vibhishan now 5 Dec 19:00). 4 Dec 07:00 slot is empty.
- Studio date/time tip: type date in the picker textbox (triple-click ref, type, Enter); set time with JS execCommand insertText on #time-of-day-container input (typing via clicks did not stick). A "We're still checking your content" dialog appears after Schedule: click Got it.
- YT_REFRESH_TOKEN still invalid_grant (upload.yml failed 3 Dec 07:14 UTC).

## 3 Dec evening — Clip Library in JioCloud
- Aditya: keep good clips (drone, aarti, ghats, diyas…) in JioCloud folder, not loose in Downloads. Library: C:\Users\adity\JC-Aditya P-7c5e\Clip_Library\{Drone_Aerial,Aarti,Ghats_River,Diyas_Night,Temples_Bells,Mountains,Sadhus_People} + index.json (uses count; max 2 uses per clip). Clips normalised 1080x1920 30fps, no audio, <=20 s, <=25 MB (so device_commit stagedPath works). 19 clips at setup; 11 retired clips (already used twice) kept out.
- New Pexels downloads: browser pane only lets ~1-2 programmatic downloads through now; a button clicked via computer tool works better. After use, transcode good ones into the library and bump uses in index.json.
- FreeLLMAPI desktop app on laptop (local OpenAI-style router: Gemini chat 96M tok/mo, Gemini/Kokoro/Riva TTS, FLUX/Pollinations images, CogVideoX 5/day). Only reachable on the laptop; candidate for free Hindi TTS instead of ElevenLabs.
- 3 Dec night: Kumbh Katha series started. Bhaag 1 = trailer 90 (Veo AI + real, 4 Dec 07:00, MvAYg1i6Ryc). Bhaag 2 = 91 "1760 Haridwar clash" (4 Dec 16:00, nP_KWAZ3Ssw), ends with cliffhanger for Bhaag 3: "pehla snan kis akhade ka?". Topics already covered (don't repeat): 4 sthan/amrit drops, Naga first snan, Har ki Pauri x2, snan dates, first-timer tips, bahiyan, kalpvas, 1760 clash. Format: text-led (no voice), "कुंभ कथा • भाग N" label, end card Subscribe.

## 4 Dec (07:23 IST run) — 92 Maricha, 93 Kushavart, 94 Somnath rebuild
- Slots: 92 12 Dec 19:00, 93 13 Dec 07:00, 94 13 Dec 13:00. Next free: 13 Dec 19:00. Pending 66-86 + 92-94 (24); first due 66 on 5 Dec 19:00 IST.
- Upload: token invalid_grant (upload.yml failed 3 Dec); not retried. Needs Studio browser route in the laptop chat.
- Lessons: (1) own data 14 days stale (7,997 views, 7 subs); (2) 24 pending = 8 days of video, bottleneck is publishing, not production; (3) Vivah Panchami is 14 Dec: next run (5 Dec) must make that video for 14 Dec 07:00.
- Engine: specs7.py. Cloud checkout starts detached: `git checkout main && git merge --ff-only origin/main` first.

## 5 Dec (07:23 IST run) — 95 Mandvi (Vivah Panchami), 96 Kumbh yog, 97 Kashi rebuild
- Slots: 96 13 Dec 19:00, 95 14 Dec 07:00, 97 14 Dec 13:00. Next free: 14 Dec 19:00.
- Upload: upload.yml still failing (5 Dec 00:23 UTC), not retried. URGENT: 66 due 5 Dec 19:00 IST; 66-86 + 92-97 need the Studio browser route.
- Lessons: (1) own data 15 days stale (7,997 views, 7 subs); (2) 27 pending = 9 days of video, publishing is the bottleneck; (3) vidIQ credits 0 until 12 Dec, so no competitor numbers.
- Gita Jayanti 20 Dec: make its video by about 8-10 Dec and slot it on 20 Dec 07:00.
- Engine: specs8.py.

## 5 Dec 2026 (evening)
- Videos 66-97 (27) scheduled in Studio, 6 Dec 07:00 to 14 Dec 19:00 (3/day, 07/13/19 IST). Next free slot: 15 Dec 07:00.
- Studio route (Browser pane, JS): fetch mp4 from raw.githubusercontent, DataTransfer into input[type=file]. Time: click time input, then click the matching tp-yt-paper-item (typing does not commit). Date: click span.calendar-day (skip disabled/invisible). JS call cap 45s: run loop in background, poll window.LOG.
- Queue order was 96 before 95 (slots follow queue order).

## 6 Dec (07:23 IST run) — 98 Sulochana, 99 Chandi Devi, 100 Kedarnath Bhim Shila
- Slots: 98 15 Dec 07:00, 99 15 Dec 13:00, 100 15 Dec 19:00 (pending). Next free: 16 Dec 07:00. Need the laptop Studio route before 15 Dec.
- Upload: new items not due within 48 h; token not retried (invalid_grant last known 5 Dec).
- Lessons: (1) own data 16 days stale (last snapshot 20 Nov: 7,997 views, 7 subs); (2) 27 videos scheduled 6-14 Dec = 9 days of buffer, so get fresh Studio stats for them in the laptop chat; (3) vidIQ 0 credits until 12 Dec and web search gave no competitor view counts.
- Gita Jayanti 20 Dec: make its video in the 7-8 Dec runs and put it at 20 Dec 07:00.
- Engine: specs9.py, presets sul/megh, kind bhim; hill scenes now shifted down so hook text clears the flag.

## 7 Dec (07:23 IST run) — 101 Kaikeyi, 102 Gangadwar, 103 Omkareshwar chaupad
- Slots: 101 16 Dec 07:00, 102 16 Dec 13:00, 103 16 Dec 19:00 (pending). Next free: 17 Dec 07:00. Gita Jayanti (20 Dec, confirmed) video: make in 8-9 Dec run, slot 20 Dec 07:00.
- Upload: not retried; token invalid_grant (last known). 98-103 need the laptop Studio route (98 due 15 Dec 07:00).
- Lessons: (1) own data 17 days stale (7,997 views, 7 subs); (2) Kumbh web results are news only, no Shorts numbers; (3) 6 items pending (98-103), 9 days of buffer incl. scheduled ones.
- Engine: specs10.py, preset kai. Fresh container: /root/sd/mk_tts.py now saved in engine/painted/mk_tts_new.py.

## 8 Dec (07:23 IST run) — 104 Bharat, 105 Naga bhasma, 106 Kedarnath shitkal, 107 Gita Jayanti
- Slots: 104 17 Dec 07:00, 105 17 Dec 13:00, 106 17 Dec 19:00, 107 Gita Jayanti 20 Dec 07:00 (festival, fixed). NEXT FREE: 18 Dec 07:00 (fill 18 Dec 07/13/19, 19 Dec 07/13/19, then 20 Dec 13:00): do NOT just take "after last publish_at".
- Upload: not retried; stats workflow failed 7 Dec (token invalid_grant). 98-107 need the laptop Studio route (98 due 15 Dec 07:00).
- Lessons: (1) own data 18 days stale (7,997 views, 7 subs), vidIQ 0 credits until 12 Dec; (2) 10 items pending (98-107) = 3+ days of buffer after 14 Dec, plus 6-14 Dec already scheduled; (3) Kedarnath kapat closed 11 Nov 2026 and winter-darshan news is live, so time-linked Jyotirling topics are available (next: Badri/Kedar winter, Shivratri 2027 build-up).
- Engine: specs11.py; Gita uses vis=Krishna, kar=Arjun, sup=Sanjay, dak=Dhritarashtra (blink). h3 can be any label (e.g. "गीता जयंती स्पेशल").

## 9 Dec (07:23 IST run) — 108 Shatrughan, 109 Amrit snan, 110 Srisailam
- Slots: 108 18 Dec 07:00, 109 18 Dec 13:00, 110 18 Dec 19:00 (pending). 107 Gita fixed 20 Dec 07:00. NEXT FREE: 19 Dec 07:00 (fill 19 Dec 07/13/19, then 20 Dec 13:00, 20 Dec 19:00).
- Upload: not retried; stats.yml failed 8 Dec (invalid_grant). 98-110 need the laptop Studio route (98 due 15 Dec 07:00).
- Lessons: (1) own data 19 days stale (7,997 views, 7 subs); vidIQ credits reset 12 Dec, use them for channel_stats then; (2) 13 items pending (98-110) = 4+ days after 14 Dec; (3) all 3 renders 32.8-34.8 s, well under 58 s, 7 lines each.
- Engine: specs12.py, preset shat in mkparts.py.

## 10 Dec (07:23 IST run) — 111 Nishadraj Guh, 112 Bilkeshwar, 113 Rameshwaram 22 kund
- Slots: 111 19 Dec 07:00, 112 19 Dec 13:00, 113 19 Dec 19:00 (pending). 107 Gita fixed 20 Dec 07:00. NEXT FREE: 20 Dec 13:00, 20 Dec 19:00, then 21 Dec 07:00.
- Upload: not retried (token invalid_grant, stats.yml failed 9 Dec). 98-113 need the laptop Studio route; 98 is due 15 Dec 07:00.
- Lessons: (1) own data 20 days stale (7,997 views, 7 subs); on/after 12 Dec use vidIQ credits (150) for channel_stats; (2) 16 items pending (98-113) = 5+ days after 14 Dec, publishing is the bottleneck; (3) today's renders 35.2-37.9 s, under 58 s but above the 30-35 s target: keep lines shorter (~85% of today's length).
- Engine: specs13.py, preset guh and kind wells in mkparts.py.

## 11 Dec (07:23 IST run) — 114 Lankini, 115 Jahnavi, 116 12-Jyotirling shlok
- Slots: 114 20 Dec 13:00, 115 20 Dec 19:00, 116 21 Dec 07:00 (pending). NEXT FREE: 21 Dec 13:00. Festival check for 23 Dec onward (verify Dattatreya/Annapurna Jayanti dates before making).
- Upload: not retried (token invalid_grant; stats.yml failed 10 Dec). 98-116 need the laptop Studio route; 98 is due 15 Dec 07:00.
- Lessons: (1) own data 21 days stale (7,997 views, 7 subs); 12 Dec ke baad vidIQ 150 credits se channel_stats (5 credits) pehle lo; (2) 19 items pending = 6+ days of video after 14 Dec; (3) shorter lines worked: today 31.4-33.7 s vs 35.2-37.9 s yesterday.
- Engine: specs14.py; preset lank, kinds gate and jahnu (mode in/out), cards take step= for faster reveal.

## 11 Dec (chat) — analysis band
- Aditya: "sabb analysis permanently close karo". No stats pulls, competitor/trend research, analysis files, lessons or weekly reports from now. Web search only to verify video facts/dates.
