#!/usr/bin/env python3
"""Render the pre-registered BAO-REWIND hold-lever steps and the lever/fader track.

The mapping is a reconstruction of the original song-mapping script, verified
against PUBLIC-BAO-REWIND.mp3 (correlation 1.0, lag 0). Hold offsets and the
lever-track shape are those in HOLD-LEVER-TEST-PREREG.md.
"""
import numpy as np, os, sys, subprocess, json
from scipy.ndimage import uniform_filter1d
from scipy.io import wavfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
Z = np.load(os.path.join(HERE, "bao_rewind_song_arrays.npz"))
k, Ppre, Ppost, zslice = Z["k"], Z["Ppre"], Z["Ppost"], Z["z20inj_slice48"]
sm = lambda P: uniform_filter1d(np.log(P), 15, mode="nearest")
wig = lambda P: np.exp(np.log(P) - sm(P))
wpre, wpost = wig(Ppre), wig(Ppost)
FS = 44100
f0 = 110 * (880 / 110) ** ((np.log(k) - np.log(k[0])) / (np.log(k[-1]) - np.log(k[0])))

def tone(w, dur, glide0, glide1, glide_path=None):
    n = int(round(dur * FS))
    t = np.arange(n) / FS
    out = np.zeros(n)
    if glide_path is None:
        gl = glide0 + (glide1 - glide0) * (t / dur if dur else 0)
    else:
        gl = np.asarray(glide_path[:n], float)
    for i in range(len(k)):
        if np.ndim(w) == 1:
            a = max(float(w[i] - 0.85), 0.0)
            amp = a
            use_t = False
        else:
            amp = np.maximum(np.interp(t / dur, np.linspace(0, 1, w.shape[0]), w[:, i]) - 0.85, 0.0)
            use_t = True
        phase = np.cumsum(f0[i] * gl) / FS
        if use_t:
            out += amp * np.sin(2 * np.pi * phase)
        else:
            out += amp * np.sin(2 * np.pi * phase)
    return out

def residual_scan(dur=4.0):
    sl = np.abs(zslice)
    row = sl.mean(axis=0)
    row = (row - row.min()) / (np.ptp(row) + 1e-9)
    t = np.arange(int(round(dur * FS))) / FS
    env = np.interp(t / dur, np.linspace(0, 1, len(row)), row)
    return env * np.sin(2 * np.pi * (220 + 440 * env) * t) * (np.sin(2 * np.pi * 4 * t) > 0)

def fade_norm(x, peak=0.7, fade_s=0.05):
    x = np.asarray(x, float)
    x = x / (np.abs(x).max() + 1e-9) * peak
    fade = int(fade_s * FS)
    x[:fade] *= np.linspace(0, 1, fade)
    x[-fade:] *= np.linspace(1, 0, fade)
    return x

def render_step(hold_scale, start_scale=1.0, end_scale=1.0):
    tm = np.linspace(0, 1, 9)[:, None]
    Wrew = (1 - tm) * wpre[None, :] + tm * wpost[None, :]
    Wrep = Wrew[::-1]
    rew = tone(Wrew, 8.0, start_scale, hold_scale)
    hold = tone(wpost, 2.0, hold_scale, hold_scale)
    rep = tone(Wrep, 8.0, hold_scale, end_scale)
    scan = residual_scan(4.0)
    return fade_norm(np.concatenate([rew, hold, rep, scan]))

def hold_offset_octaves(t):
    return 1.5 + 1.5 * np.sin(2 * np.pi * t / 16.0)

def hold_scale_at(t):
    return 0.5 * (2.0 ** hold_offset_octaves(t))

def render_lever():
    # four 8 s gestures (3 + 2 + 3), then 4 s scan; total 36 s
    tm = np.linspace(0, 1, 9)[:, None]
    Wrew = (1 - tm) * wpre[None, :] + tm * wpost[None, :]
    Wrep = Wrew[::-1]
    parts = []
    for g in range(4):
        t0 = g * 8.0
        t_rew = t0 + np.arange(int(round(3.0 * FS))) / FS
        t_hold = t0 + 3.0 + np.arange(int(round(2.0 * FS))) / FS
        t_rep = t0 + 5.0 + np.arange(int(round(3.0 * FS))) / FS
        h_rew_end = hold_scale_at(t0 + 3.0)
        h_rep_start = hold_scale_at(t0 + 5.0)
        rew = tone(Wrew, 3.0, 1.0, h_rew_end, glide_path=np.linspace(1.0, h_rew_end, len(t_rew)))
        hold = tone(wpost, 2.0, h_rew_end, h_rep_start, glide_path=hold_scale_at(t_hold))
        rep = tone(Wrep, 3.0, h_rep_start, 1.0, glide_path=np.linspace(h_rep_start, 1.0, len(t_rep)))
        parts.extend([rew, hold, rep])
    parts.append(residual_scan(4.0))
    x = np.concatenate(parts)
    assert abs(len(x) / FS - 36.0) < 1e-6, len(x) / FS
    return fade_norm(x)

def write_wav_mp3(x, wav_path, bitrate="128k"):
    wavfile.write(wav_path, FS, (x * 32767).astype(np.int16))
    mp3 = wav_path[:-4] + ".mp3" if wav_path.endswith(".wav") else wav_path + ".mp3"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav_path, "-b:a", bitrate, mp3], check=True)
    return mp3

STEPS = [
    dict(step=0, offset=0.0, hold=0.5, name="PUBLIC-BAO-HOLD-0-ARMS-UP", arm="V, arms up (original hold)"),
    dict(step=1, offset=1.0, hold=1.0, name="PUBLIC-BAO-HOLD-1-LEVEL", arm="level arms"),
    dict(step=2, offset=1.5, hold=0.5 * 2**1.5, name="PUBLIC-BAO-HOLD-2-ARMS-DOWN-1.5", arm="arms slope down (+1.5 octaves)"),
    dict(step=3, offset=2.0, hold=2.0, name="PUBLIC-BAO-HOLD-3-ARMS-DOWN-2", arm="steeper down (+2 octaves)"),
    dict(step=4, offset=3.0, hold=4.0, name="PUBLIC-BAO-HOLD-4-ARMS-DOWN-3", arm="steepest down (+3 octaves)"),
]

def main():
    music = os.path.join(ROOT, "music")
    os.makedirs(music, exist_ok=True)
    # write a json of planned scales (computed, not invented)
    meta = []
    for s in STEPS:
        x = render_step(s["hold"])
        wav = os.path.join(music, s["name"] + ".wav")
        mp3 = write_wav_mp3(x, wav)
        print("wrote", mp3, "dur", len(x)/FS, "hold", s["hold"])
        meta.append(dict(step=s["step"], offset_octaves=s["offset"], hold_scale=float(s["hold"]),
                         arm=s["arm"], path=mp3, duration_s=len(x)/FS))
    x = render_lever()
    wav = os.path.join(music, "PUBLIC-BAO-HOLD-LEVER-FADER.wav")
    mp3 = write_wav_mp3(x, wav)
    print("wrote", mp3, "dur", len(x)/FS)
    meta.append(dict(step="lever", path=mp3, duration_s=len(x)/FS,
                     offset_formula="1.5 + 1.5*sin(2*pi*t/16) for t in 0..32 s, then 4 s scan"))
    json.dump(meta, open(os.path.join(HERE, "render_index.json"), "w"), indent=1)

if __name__ == "__main__":
    main()
