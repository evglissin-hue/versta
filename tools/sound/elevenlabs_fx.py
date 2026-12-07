#!/usr/bin/env python3
"""Master the story effects generated with ElevenLabs Sound Effects into public/sounds/fx/.

    python3 tools/sound/elevenlabs_fx.py RAW_DIR            # master every effect in tools/sound/elevenlabs-fx.json
    python3 tools/sound/elevenlabs_fx.py RAW_DIR crowd rain # only these

Since December 2026 every story effect is generated with ElevenLabs (model eleven_text_to_sound_v3) from the prompt in
tools/sound/elevenlabs-fx.json; the takes live in the ElevenLabs flow named there. Download the chosen take of each
effect to RAW_DIR/<name>.mp3 (outside the repo), then run this. Each file is cut to its `seconds` from its loudest
stretch, high-passed, leading silence trimmed, faded, normalised to about -27 LUFS with the peak under -3 dBFS and
written as mono 64 kbps mp3, the same targets as tools/sound/build_sounds.py. The tool then writes the effect's label
and real length into src/audio/catalogue.json and its credit into src/audio/credits-sounds.json. Run
`python3 tools/sound/build_sounds.py check` and `credits` afterwards.

The recorded loops and signals still come from tools/sound/build_sounds.py and tools/sound/sfx/make.py.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from build_sounds import KIND, SR, decode, loudest, measure_lufs  # noqa: E402

SPEC = HERE / "elevenlabs-fx.json"
CATALOGUE = ROOT / "src" / "audio" / "catalogue.json"
CREDITS = ROOT / "src" / "audio" / "credits-sounds.json"
OUT = ROOT / "public" / "sounds" / "fx"


def master(src: Path, dst: Path, seconds: float, highpass: int, lowpass: int | None) -> float:
    lim = KIND["fx"]
    x = decode(src)
    length = min(seconds, len(x) / SR)
    start = loudest(x, length)
    filt = [f"highpass=f={highpass}:poles=2"]
    if lowpass:
        filt.append(f"lowpass=f={lowpass}:poles=2")
    filt.append("silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.05")
    fo = min(0.5, length * 0.15)
    filt.append(f"afade=t=in:d=0.03,afade=t=out:st={max(length - fo, 0.1):.2f}:d={fo:.2f}")
    tmp = dst.with_name(f"_{dst.stem}.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{start:.2f}", "-t", f"{length:.2f}", "-i", str(src), "-ac", "1",
                    "-ar", str(SR), "-af", ",".join(filt), str(tmp)], check=True)
    gain = lim["lufs"] - measure_lufs(tmp)
    ceiling = 10 ** ((lim["peak"] - 0.5) / 20)
    comp = ""
    for _ in range(4):
        # sharp transients (a mallet, a crackling fire) hit the limiter and come out quiet: compress them, then try again
        post = f"{comp}volume={gain:.2f}dB,alimiter=limit={ceiling:.3f}:attack=2:release=60:level=disabled"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp), "-af", post, "-ac", "1", "-b:a", f"{lim['kbps']}k", str(dst)], check=True)
        short = lim["lufs"] - measure_lufs(dst)
        if short < 0.8:
            break
        gain += short
        comp = "acompressor=threshold=-30dB:ratio=4:attack=3:release=120:makeup=1,"
    tmp.unlink()
    secs = round(len(decode(dst)) / SR, 1)
    print(f"fx/{dst.stem}: {length:.1f} s from {start:.1f} s, gain {gain:+.1f} dB{' compressed' if comp else ''}")
    return secs


def compact(cat: dict) -> str:
    """The catalogue in its own layout: one line per entry, inside one block per kind."""
    blocks = []
    for kind, entries in cat.items():
        rows = [f"    {json.dumps(k)}: {{ " + ", ".join(f"{json.dumps(a)}: {json.dumps(b, ensure_ascii=False)}" for a, b in v.items()) + " }"
                for k, v in entries.items()]
        blocks.append(f"  {json.dumps(kind)}: {{\n" + ",\n".join(rows) + "\n  }")
    return "{\n" + ",\n".join(blocks) + "\n}\n"


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    raw = Path(sys.argv[1])
    only = set(sys.argv[2:])
    spec = json.loads(SPEC.read_text())
    cat = json.loads(CATALOGUE.read_text())
    credits = {e["file"]: e for e in json.loads(CREDITS.read_text())}
    missing = 0
    for fx in spec["effects"]:
        name = fx["name"]
        if only and name not in only:
            continue
        src = raw / f"{name}.mp3"
        if not src.exists():
            print(f"missing {src}")
            missing += 1
            continue
        secs = master(src, OUT / f"{name}.mp3", float(fx["seconds"]), int(fx.get("highpass", 60)), fx.get("lowpass"))
        cat["effects"][name] = {"label": fx["label"], "seconds": secs}
        credits[f"sounds/fx/{name}.mp3"] = {
            "file": f"sounds/fx/{name}.mp3", "title": fx["prompt"], "author": "ElevenLabs Sound Effects, generated for Versta",
            "licence": spec["licence"], "source": spec["source"],
            "cut": f"{secs:.0f} s of a take from {spec['model']}",
        }
    CATALOGUE.write_text(compact(cat))
    CREDITS.write_text(json.dumps(sorted(credits.values(), key=lambda e: e["file"]), indent=1, ensure_ascii=False) + "\n")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
