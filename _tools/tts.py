#!/usr/bin/env python3
"""Local text-to-speech with Kokoro (Apache 2.0, runs offline on CPU; no API, no account).

Run with the Kokoro virtual environment's Python (make_video.py does this for you):
    ~/.venvs/kokoro/bin/python _tools/tts.py VOICE SPEED OUT_DIR < lines.json
lines.json is a list of [name, text]; writes OUT_DIR/<name>.wav (24 kHz, 16-bit mono).
"""
import json
import pathlib
import sys
import warnings

warnings.filterwarnings("ignore")
import numpy as np
import soundfile as sf
from kokoro import KPipeline

voice, speed, out = sys.argv[1], float(sys.argv[2]), pathlib.Path(sys.argv[3])
out.mkdir(parents=True, exist_ok=True)
pipe = KPipeline(lang_code=voice[0], repo_id="hexgrad/Kokoro-82M")
for name, text in json.load(sys.stdin):
    parts = [a.numpy() if hasattr(a, "numpy") else a for _, _, a in pipe(text, voice=voice, speed=speed)]
    audio = np.concatenate(parts) if parts else np.zeros(2400)
    sf.write(out / f"{name}.wav", audio, 24000, subtype="PCM_16")
    print(name, f"{len(audio) / 24000:.2f}", flush=True)
