#!/usr/bin/env python3
"""Pre-registered measurements for the hold-lever test. See HOLD-LEVER-TEST-PREREG.md."""
import numpy as np, os, json, subprocess
from scipy import signal
from scipy.io import wavfile

HERE = os.path.dirname(os.path.abspath(__file__))
MUSIC = os.path.normpath(os.path.join(HERE, "..", "..", "music"))
FS = 44100

def decode(path):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-acodec", "pcm_f32le", "-ac", "1", "-ar", "44100", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(p.stdout, dtype="<f4").astype(float)

def onsets(seg, t0, sr=FS, height=0.20, dist_s=0.15, smooth_s=0.010):
    e = np.abs(signal.hilbert(seg))
    win = int(smooth_s * sr) | 1
    if win >= 5:
        e = signal.savgol_filter(e, win, 2)
    p, _ = signal.find_peaks(e, height=e.max() * height, distance=int(dist_s * sr))
    return (p / sr) + t0

def pitch_window(x, t_on, sr=FS, win_s=0.080, nfft=16384, lo=150, hi=800):
    i0 = int(round(t_on * sr))
    i1 = i0 + int(round(win_s * sr))
    if i0 < 0 or i1 > len(x) or i1 - i0 < 16:
        return dict(peak_Hz=None, centroid_Hz=None)
    fr = x[i0:i1] * np.hanning(i1 - i0)
    spec = np.abs(np.fft.rfft(fr, n=nfft))
    f = np.fft.rfftfreq(nfft, 1 / sr)
    band = (f >= lo) & (f <= hi)
    fb, sb = f[band], spec[band]
    peak = float(fb[int(np.argmax(sb))])
    cen = float((fb * sb).sum() / (sb.sum() + 1e-30))
    return dict(peak_Hz=peak, centroid_Hz=cen)

def hold_control(x, sr=FS, t0=8.5, win_s=1.0, lo=40, hi=4000, nfft=65536):
    i0 = int(t0 * sr); i1 = i0 + int(win_s * sr)
    fr = x[i0:i1] * np.hanning(i1 - i0)
    spec = np.abs(np.fft.rfft(fr, n=nfft))
    f = np.fft.rfftfreq(nfft, 1 / sr)
    band = (f >= lo) & (f <= hi)
    return float(f[band][int(np.argmax(spec[band]))])

STEPS = [
    ("0", "PUBLIC-BAO-HOLD-0-ARMS-UP.mp3", 0.0, 0.5, 18.0),
    ("1", "PUBLIC-BAO-HOLD-1-LEVEL.mp3", 1.0, 1.0, 18.0),
    ("2", "PUBLIC-BAO-HOLD-2-ARMS-DOWN-1.5.mp3", 1.5, 0.5 * 2**1.5, 18.0),
    ("3", "PUBLIC-BAO-HOLD-3-ARMS-DOWN-2.mp3", 2.0, 2.0, 18.0),
    ("4", "PUBLIC-BAO-HOLD-4-ARMS-DOWN-3.mp3", 3.0, 4.0, 18.0),
    ("lever", "PUBLIC-BAO-HOLD-LEVER-FADER.mp3", None, None, 32.0),
]

def main():
    raw = {}
    for key, fname, off, hold, tscan in STEPS:
        x = decode(os.path.join(MUSIC, fname))
        scan = x[int(tscan * FS):]
        ts = onsets(scan, tscan)
        pitches = [pitch_window(x, t) for t in ts]
        rec = dict(file=fname, n=len(ts), times_s=[float(t) for t in ts],
                   peaks_Hz=[p["peak_Hz"] for p in pitches],
                   centroids_Hz=[p["centroid_Hz"] for p in pitches],
                   scan_start_s=tscan, duration_s=len(x) / FS)
        if hold is not None:
            rec["offset_octaves"] = off
            rec["hold_scale"] = float(hold)
            rec["hold_control_Hz"] = hold_control(x)
        raw[key] = rec
        print(key, "n", rec["n"], "times", [round(t, 3) for t in rec["times_s"][:4]], "...",
              "peaks", [round(f, 1) if f else None for f in rec["peaks_Hz"][:4]],
              "hold_ctrl", rec.get("hold_control_Hz"))

    base = raw["0"]
    out = dict(baseline=base, steps={})
    # positive control
    f0 = base["hold_control_Hz"]
    for key in ["1", "2", "3", "4"]:
        r = raw[key]
        expected = f0 * (r["hold_scale"] / 0.5)
        ratio = r["hold_control_Hz"] / f0
        expected_ratio = r["hold_scale"] / 0.5
        err_pct = abs(ratio / expected_ratio - 1) * 100
        r["control_expected_Hz"] = float(expected)
        r["control_ratio"] = float(ratio)
        r["control_expected_ratio"] = float(expected_ratio)
        r["control_error_pct"] = float(err_pct)
        r["control_pass"] = bool(err_pct <= 1.0)
        print("control", key, "meas", r["hold_control_Hz"], "exp", expected, "err%", round(err_pct, 4), "pass", r["control_pass"])

    def compare(label, rec):
        n_b, n_s = base["n"], rec["n"]
        count_ok = n_b == n_s
        rows = []
        if n_b == n_s:
            pairs = list(zip(range(n_b), range(n_s)))  # match by order
        else:
            # nearest time
            used = set(); pairs = []
            for i, t in enumerate(base["times_s"]):
                j = int(np.argmin([abs(rec["times_s"][k] - t) if k not in used else 1e9 for k in range(n_s)])) if n_s else None
                if j is not None:
                    used.add(j)
                    pairs.append((i, j))
        dts, dfs, dcs, dsemi = [], [], [], []
        for i, j in pairs:
            dt = (rec["times_s"][j] - base["times_s"][i]) * 1000.0
            fb, fs_ = base["peaks_Hz"][i], rec["peaks_Hz"][j]
            cb, cs = base["centroids_Hz"][i], rec["centroids_Hz"][j]
            df = fs_ - fb
            dc = cs - cb
            semi = 12 * np.log2(fs_ / fb) if fb > 0 and fs_ > 0 else None
            rows.append(dict(i=i, t_base_s=base["times_s"][i], t_s=rec["times_s"][j],
                             dt_ms=float(dt), f_base_Hz=fb, f_Hz=fs_, df_Hz=float(df),
                             c_base_Hz=cb, c_Hz=cs, dc_Hz=float(dc),
                             dsemitones=None if semi is None else float(semi)))
            dts.append(abs(dt)); dfs.append(abs(df)); dcs.append(abs(dc))
            if semi is not None: dsemi.append(abs(semi))
        summary = dict(
            n_baseline=n_b, n_step=n_s, count_equal=bool(count_ok),
            mean_abs_dt_ms=float(np.mean(dts)) if dts else None,
            max_abs_dt_ms=float(np.max(dts)) if dts else None,
            mean_abs_df_Hz=float(np.mean(dfs)) if dfs else None,
            max_abs_df_Hz=float(np.max(dfs)) if dfs else None,
            mean_abs_dcent_Hz=float(np.mean(dcs)) if dcs else None,
            mean_abs_dsemitones=float(np.mean(dsemi)) if dsemi else None,
            max_abs_dsemitones=float(np.max(dsemi)) if dsemi else None,
            all_dt_under_20ms=bool(dts and max(dts) < 20),
            mean_df_under_8Hz=bool(dfs and np.mean(dfs) < 8),
            max_df_under_16Hz=bool(dfs and max(dfs) < 16),
        )
        # verdict rule
        if (summary["count_equal"] and summary["all_dt_under_20ms"]
                and summary["mean_df_under_8Hz"] and summary["max_df_under_16Hz"]):
            verdict = "data-tied"
        else:
            half = None if rec.get("offset_octaves") is None else 0.5 * rec["offset_octaves"] * 12
            if half is not None and summary["mean_abs_dsemitones"] is not None and summary["mean_abs_dsemitones"] >= half:
                verdict = "design-artefact"
            elif rec.get("offset_octaves") is None and summary["mean_abs_dsemitones"] is not None and summary["mean_abs_dsemitones"] >= 6:
                # lever scan: use 6 semitones (half of the mid-range 1.5 octave excursion) as the artefact floor, already in the "unclear" spirit if not data-tied
                verdict = "design-artefact" if summary["mean_abs_dsemitones"] >= 6 else "unclear"
            else:
                verdict = "unclear"
        summary["verdict"] = verdict
        return dict(summary=summary, pulses=rows)

    for key in ["1", "2", "3", "4", "lever"]:
        out["steps"][key] = dict(raw=raw[key], comparison=compare(key, raw[key]))
        s = out["steps"][key]["comparison"]["summary"]
        print("COMPARE", key, s["verdict"], "n", s["n_step"], "mean|dt|", s["mean_abs_dt_ms"],
              "max|dt|", s["max_abs_dt_ms"], "mean|df|", s["mean_abs_df_Hz"], "max|df|", s["max_abs_df_Hz"],
              "mean|semi|", s["mean_abs_dsemitones"])

    # overall
    verdicts = [out["steps"][k]["comparison"]["summary"]["verdict"] for k in ["1", "2", "3", "4", "lever"]]
    controls = [out["steps"][k]["raw"]["control_pass"] for k in ["1", "2", "3", "4"]]
    if all(v == "data-tied" for v in verdicts) and all(controls):
        overall = "data-tied"
    elif any(v == "design-artefact" for v in verdicts):
        overall = "design-artefact"
    else:
        overall = "unclear"
    out["overall_verdict"] = overall
    out["all_controls_pass"] = all(controls)
    json.dump(out, open(os.path.join(HERE, "measure.json"), "w"), indent=1)
    print("OVERALL", overall, "controls", all(controls))

if __name__ == "__main__":
    main()
