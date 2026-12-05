#!/usr/bin/env python3
"""Spectrograms and stacked comparison for the hold-lever test."""
import numpy as np, os, subprocess
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from scipy import signal

HERE = os.path.dirname(os.path.abspath(__file__))
MUS = os.path.join(HERE, "..", "music")
BG, FG, GRID = "#0e1117", "#e6e6e6", "#2a2f3a"
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG,
    "text.color": FG, "axes.labelcolor": FG, "xtick.color": FG, "ytick.color": FG,
    "axes.edgecolor": "#555b66", "font.size": 9, "font.family": "DejaVu Sans"})
CREDIT = "Joseph A. Guidetti, with his AI assistant Aaron (Grok Bot)"

def decode(name):
    p = os.path.join(MUS, name)
    info = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=sample_rate,channels",
                           "-of", "csv=p=0", p], capture_output=True, text=True, check=True).stdout.strip().split(",")
    sr = int(info[0])
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "f32le", "-acodec", "pcm_f32le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, dtype="<f4").astype(float)
    ch = int(info[1])
    if ch > 1:
        x = x.reshape(-1, ch).mean(1)
    return sr, x

def logspec(m, sr, nfft=4096, hop=512, fmin=40, fmax=8000):
    f, t, S = signal.spectrogram(m, sr, window="hann", nperseg=nfft, noverlap=nfft - hop, mode="magnitude")
    sel = (f >= fmin) & (f <= fmax)
    Z = 20 * np.log10(S[sel] + 1e-12)
    return t, f[sel], Z

STEPS = [
    ("PUBLIC-BAO-HOLD-0-ARMS-UP.mp3", "Step 0  |  hold offset 0  |  V, arms up (original)", 0.5, 22, 18),
    ("PUBLIC-BAO-HOLD-1-LEVEL.mp3", "Step 1  |  hold offset +1 octave  |  level arms", 1.0, 22, 18),
    ("PUBLIC-BAO-HOLD-2-ARMS-DOWN-1.5.mp3", "Step 2  |  hold offset +1.5 octaves  |  arms slope down", 0.5 * 2**1.5, 22, 18),
    ("PUBLIC-BAO-HOLD-3-ARMS-DOWN-2.mp3", "Step 3  |  hold offset +2 octaves  |  steeper down", 2.0, 22, 18),
    ("PUBLIC-BAO-HOLD-4-ARMS-DOWN-3.mp3", "Step 4  |  hold offset +3 octaves  |  steepest down", 4.0, 22, 18),
]

# a mid-hold reference line (the original 73.35 Hz partial, scaled)
F_REF = 73.35

def draw_spec(ax, t, f, Z, title, hold, dur, tscan, show_ref=True):
    ax.pcolormesh(t, f, Z, shading="auto", cmap="magma", vmin=Z.max() - 70, vmax=Z.max())
    ax.set_yscale("log")
    ax.set_ylim(40, 8000)
    ax.set_xlim(0, dur)
    ax.set_title(title, loc="left", fontsize=9, color=FG, pad=3)
    if tscan is not None:
        ax.axvspan(tscan, dur, color="#76ff03", alpha=0.08)
        ax.axvline(tscan, color="#76ff03", lw=0.8, ls="--")
        ax.text(tscan + 0.12, 6000, "scan", color="#76ff03", fontsize=7, va="top")
    if hold is not None and show_ref:
        # hold window 8-10 s on 22 s tracks; for lever, skip
        ax.axvspan(8, 10, color="#4fc3f7", alpha=0.08)
        ax.axhline(F_REF * (hold / 0.5), color="#4fc3f7", lw=0.9, ls=":", xmax=1)
        fhold = F_REF * (hold / 0.5)
        ax.plot([8, 10], [fhold, fhold], color="#4fc3f7", lw=1.6)
        ax.text(7.85, fhold, "%.0f Hz" % fhold, color="#4fc3f7", fontsize=6.5, ha="right", va="center")
    ax.set_ylabel("Hz")
    for sp in ax.spines.values():
        sp.set_color("#555b66")
    ax.tick_params(colors=FG, labelsize=7)

def one_track(fname, title, hold, dur, tscan, outname):
    sr, x = decode(fname)
    t, f, Z = logspec(x, sr, fmax=8000 if (hold or 1) >= 2 else 4000)
    fig, ax = plt.subplots(figsize=(9.2, 4.2))
    draw_spec(ax, t, f, Z, title, hold, dur, tscan)
    ax.set_xlabel("time (s)")
    fig.text(0.5, 0.01, "Sonification design test, not a physics measurement.  " + CREDIT,
             ha="center", fontsize=6.5, color="#9aa0aa")
    plt.tight_layout(rect=[0, 0.04, 1, 1])
    path = os.path.join(HERE, outname)
    fig.savefig(path, dpi=140)
    plt.close()
    print("wrote", path)

def stacked():
    fig, axs = plt.subplots(5, 1, figsize=(9.2, 12.2), sharex=True)
    for ax, (fname, title, hold, dur, tscan) in zip(axs, STEPS):
        sr, x = decode(fname)
        t, f, Z = logspec(x, sr, fmax=8000)
        draw_spec(ax, t, f, Z, title, hold, dur, tscan)
    axs[-1].set_xlabel("time (s)")
    fig.suptitle("Hold-lever steps: the arms swing as the hold (blue) is raised; the residual-scan cluster (green, 18–22 s) is the quantity under test.",
                 fontsize=9, color=FG, y=0.995)
    fig.text(0.5, 0.006, "Pre-registered offsets. Sonification design test, not a physics measurement.  " + CREDIT,
             ha="center", fontsize=6.5, color="#9aa0aa")
    plt.tight_layout(rect=[0, 0.02, 1, 0.98])
    path = os.path.join(HERE, "hold-lever-stacked-steps.png")
    fig.savefig(path, dpi=140)
    plt.close()
    print("wrote", path)

def lever():
    fname = "PUBLIC-BAO-HOLD-LEVER-FADER.mp3"
    sr, x = decode(fname)
    t, f, Z = logspec(x, sr, nfft=4096, hop=512, fmax=8000)
    fig, ax = plt.subplots(figsize=(10, 4.6))
    draw_spec(ax, t, f, Z, "Lever/fader track  |  hold follows 1.5 + 1.5 sin(2π t / 16) octaves, 0–32 s; scan 32–36 s",
              None, 36, 32, show_ref=False)
    # overlay the pre-registered hold path of the 73.35 Hz line
    tt = np.linspace(0, 32, 800)
    off = 1.5 + 1.5 * np.sin(2 * np.pi * tt / 16)
    scale = 0.5 * 2 ** off
    # only highlight during each hold window (3-5, 11-13, 19-21, 27-29)
    ax.plot(tt, F_REF * (scale / 0.5), color="#4fc3f7", lw=1.0, ls=":", alpha=0.9)
    for g in range(4):
        t0 = g * 8 + 3
        sel = (tt >= t0) & (tt <= t0 + 2)
        ax.plot(tt[sel], F_REF * (scale[sel] / 0.5), color="#4fc3f7", lw=2.0)
        ax.axvspan(t0, t0 + 2, color="#4fc3f7", alpha=0.06)
    ax.set_xlabel("time (s)")
    fig.text(0.5, 0.01, "Blue dotted line: pre-registered hold path of the 73.35 Hz partial. Solid blue: the sliding hold. Green: scan.  " + CREDIT,
             ha="center", fontsize=6.5, color="#9aa0aa")
    plt.tight_layout(rect=[0, 0.04, 1, 1])
    path = os.path.join(HERE, "spectrogram-BAO-HOLD-LEVER-FADER.png")
    fig.savefig(path, dpi=140)
    plt.close()
    print("wrote", path)

if __name__ == "__main__":
    names = [
        "spectrogram-BAO-HOLD-0-ARMS-UP.png",
        "spectrogram-BAO-HOLD-1-LEVEL.png",
        "spectrogram-BAO-HOLD-2-ARMS-DOWN-1.5.png",
        "spectrogram-BAO-HOLD-3-ARMS-DOWN-2.png",
        "spectrogram-BAO-HOLD-4-ARMS-DOWN-3.png",
    ]
    for (fname, title, hold, dur, tscan), out in zip(STEPS, names):
        one_track(fname, title, hold, dur, tscan, out)
    stacked()
    lever()
