# NRC hybrid kit backup (rebuilt 12 Dec 2026)
- engine: faceless-shorts skill + narayan skill kahani-2d example; then copy engine-core/* into src/core (main.js into src/) — captions/series tag removed, lift-axle truck option, nrc.js (nightSide, bike, gauge, rameshShot), extra.js (topRoad, topTruck, sideMirror).
- hybrid-kit: kit.py (sprites), edit_core.py (whip-pan, pop captions, dots, purple bar, bottom watermark, KAL card), sfx_gen.py, make.py (tts/data). Python = ~/.faceless-shorts/venv (uv pip install fonttools brotli opencv-python-headless pillow).
- per video: /tmp/<p>/script.json -> make.py <p> tts, data -> write src/shots.js -> capture.mjs video renders/base.mp4 -> sfx_gen.py -> g.py mix -> g.py sheet ts -> g.py final
