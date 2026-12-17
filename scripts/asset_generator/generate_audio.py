#!/usr/bin/env python3
"""Deterministic WAV audio cue synthesizer (Tier 1, stdlib-only).

Types: tone | sweep | noise | chime | click | pad
No external API, no third-party package required (uses stdlib `wave`).

  python3 generate_audio.py --out cue.wav --type tone --freq 440 --dur 1.0
  python3 generate_audio.py --out riser.wav --type sweep --freq 220 --dur 1.5
"""
import argparse
import math
import random
import struct
import sys
import wave


def _envelope(i, n, rate, attack, release):
    a = max(1, int(attack * rate))
    r = max(1, int(release * rate))
    g = 1.0
    if i < a:
        g = i / a
    if i > n - r:
        g = min(g, (n - i) / r)
    return max(0.0, g)


def _sample(kind, i, n, rate, freq, rng, dur):
    t = i / rate
    if kind == "tone":
        return math.sin(2 * math.pi * freq * t)
    if kind == "sweep":
        # linear chirp from freq -> 2*freq
        f1 = freq * 2.0
        phase = freq * t + (f1 - freq) * t * t / (2 * dur)
        return math.sin(2 * math.pi * phase)
    if kind == "noise":
        return rng.uniform(-1.0, 1.0)
    if kind == "chime":
        decay = math.exp(-3.0 * t / max(dur, 0.01))
        return decay * (math.sin(2 * math.pi * freq * t)
                        + 0.5 * math.sin(2 * math.pi * freq * 2.01 * t)
                        + 0.25 * math.sin(2 * math.pi * freq * 3.0 * t)) / 1.75
    if kind == "click":
        decay = math.exp(-t / 0.02)
        return decay * math.sin(2 * math.pi * freq * t)
    if kind == "pad":
        return (math.sin(2 * math.pi * freq * t)
                + math.sin(2 * math.pi * freq * 1.25 * t)
                + math.sin(2 * math.pi * freq * 1.5 * t)) / 3.0
    return 0.0


def synth(kind, dur, rate, freq, amp, seed):
    n = int(dur * rate)
    rng = random.Random(seed)
    frames = bytearray()
    for i in range(n):
        s = _sample(kind, i, n, rate, freq, rng, dur)
        s *= _envelope(i, n, rate, 0.01, 0.05) * amp
        s = max(-1.0, min(1.0, s))
        frames += struct.pack("<h", int(s * 32767))
    return n, frames


def main(argv=None):
    ap = argparse.ArgumentParser(description="Synthesize a WAV audio cue (stdlib).")
    ap.add_argument("--out", required=True, help="output .wav path")
    ap.add_argument("--type", default="tone",
                    choices=["tone", "sweep", "noise", "chime", "click", "pad"])
    ap.add_argument("--dur", type=float, default=1.0, help="duration in seconds")
    ap.add_argument("--freq", type=float, default=440.0, help="base frequency (Hz)")
    ap.add_argument("--rate", type=int, default=44100, help="sample rate (Hz)")
    ap.add_argument("--amp", type=float, default=0.6, help="amplitude 0..1")
    ap.add_argument("--seed", type=int, default=0, help="deterministic noise seed")
    args = ap.parse_args(argv)

    n, frames = synth(args.type, args.dur, args.rate, args.freq, args.amp, args.seed)
    with wave.open(args.out, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(args.rate)
        wf.writeframes(bytes(frames))
    print(f"[audio] wrote {args.out} ({args.type}, {args.dur}s, {n} samples)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
