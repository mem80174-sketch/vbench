#!/usr/bin/env python3
"""Ping map figures for the universal-song companion.
Reads ../music/*.mp3 (decoded with ffmpeg) and ping_map_data.json (numbers computed from the generating code and twin arrays,
and measured on the mp3 files). Writes PNGs next to this file. Illustration layers are labelled HYPOTHESIS in the figures.
Credit: Joseph A. Guidetti, with his AI assistant Aaron (Grok Bot)."""
import json, math, os, subprocess, glob
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from scipy import signal

HERE = os.path.dirname(os.path.abspath(__file__)); MUS = os.path.join(HERE, "..", "music")
DATA = json.load(open(os.path.join(HERE, "ping_map_data.json"))); A = DATA["analysis"]; M = DATA["measured"]
BG, FG, GRID = "#0e1117", "#e6e6e6", "#2a2f3a"
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": FG, "axes.labelcolor": FG,
    "xtick.color": FG, "ytick.color": FG, "axes.edgecolor": "#555b66", "font.size": 10, "axes.titlesize": 11, "font.family": "DejaVu Sans"})
CREDIT = "Joseph A. Guidetti, with his AI assistant Aaron (Grok Bot)"
TRACKS = sorted(os.path.basename(f)[:-4] for f in glob.glob(os.path.join(MUS, "*.mp3")))

def decode(name):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(MUS, name + ".mp3"), "-f", "f32le", "-acodec", "pcm_f32le", "-"], capture_output=True, check=True)
    x = np.frombuffer(p.stdout, dtype="<f4").astype(float)
    ch = int(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=channels,sample_rate", "-of", "csv=p=0", os.path.join(MUS, name + ".mp3")], capture_output=True, text=True).stdout.split(",")[1].strip()) if False else None
    info = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=sample_rate,channels", "-of", "csv=p=0", os.path.join(MUS, name + ".mp3")], capture_output=True, text=True).stdout.strip().split(",")
    sr, ch = int(info[0]), int(info[1])
    return sr, x.reshape(-1, ch)

def logspec(m, sr, nfft=4096, hop=512, fmin=20, fmax=20000, nb=360):
    f, t, S = signal.spectrogram(m, sr, window="hann", nperseg=nfft, noverlap=nfft - hop, mode="magnitude")
    S = 20 * np.log10(S + 1e-9)
    fl = np.geomspace(fmin, min(fmax, sr / 2 - 1), nb)
    out = np.empty((nb, S.shape[1]))
    edges = np.sqrt(fl[:-1] * fl[1:]); edges = np.r_[fl[0] / 1.01, edges, fl[-1] * 1.01]
    for i in range(nb):
        sel = (f >= edges[i]) & (f < edges[i + 1])
        out[i] = S[sel].max(0) if sel.any() else np.interp(fl[i], f, np.arange(len(f))) * 0 + S[np.searchsorted(f, fl[i]).clip(0, len(f) - 1)]
    return t, fl, out

def onsets(m, sr):
    nfft, hop = 2048, 441
    f, t, S = signal.stft(m, sr, nperseg=nfft, noverlap=nfft - hop)[:3]; X = np.log1p(200 * np.abs(S))
    d = np.maximum(np.diff(X, axis=1, prepend=X[:, :1]), 0); d[f < 100] = 0
    flux = d.sum(0); flux = flux - np.median(flux); mad = np.median(np.abs(flux)) * 1.4826 + 1e-9
    pk, _ = signal.find_peaks(flux, height=6 * mad + 1e-9, distance=int(0.08 * sr / hop))
    res = []
    for i in pk:
        w = d[:, i]; cen = float((f * w).sum() / (w.sum() + 1e-12)); res.append((float(t[i]), cen, float(flux[i] / mad)))
    return t, flux / mad, res

MEANING = {
 "PUBLIC-CHORD": "In-tune chord: Schumann ladder + 5.82 Hz tonic + 528 Hz (all sine tones)",
 "PUBLIC-CHORD-FIBNEG": "Fibonacci integers as hertz, with negative (inverted/conjugate) arms",
 "PUBLIC-FORWARD-INVERSE": "Crab canon: forward + time-reversed, plus interval-inverted voices",
 "PUBLIC-FORWARD-INVERSE-FIBNEG": "Crab canon on the Fibonacci / negative-arm material",
 "PUBLIC-SYMPHONY": "Full arrangement: pulsars, CMB ratios, Earth/Sun modes, pulse, GW chirp",
 "PUBLIC-SYMPHONY-FIBNEG": "Full arrangement on Fibonacci pitches and negative arms",
 "PUBLIC-COMPOSE-EQUATION": "Written equation render: ~30 voices, pings, bubbles, flow, harmonica, canon",
 "PUBLIC-COMPOSE-EQUATION-INVERSE": "Exact polarity inverse of the compose track (sign flipped, same spectrum)",
 "PUBLIC-BAO-REWIND": "Sonified MOCK BAO rewind/replay twin (not the real sky)",
 "PUBLIC-STEM-BAO-NOTE": "Sound-horizon note: 1.7364e-17 Hz x 2^64 = 320.305 Hz + harmonics",
 "PUBLIC-STEM-BIG-SMALL-12s": "HI 21 cm, Cs-133, H-alpha, H-beta lines mapped to audio",
 "PUBLIC-STEM-BUBBLES-12s": "Minnaert bubble chorus on the note pool (random onsets, seeded)",
 "PUBLIC-STEM-ELEMENT-CHORD-12s": "Atomic lines of H, O, Si, He, Au mapped with exact ratios",
 "PUBLIC-STEM-HARMONICA-12s": "Just-intonation harmonica on 93.12 Hz, blow/draw at 0.25 Hz",
 "PUBLIC-STEM-MIST-12s": "Cloud-chamber percussion: sea-level muon rate x 100 cm^2, 3500 Hz clicks",
 "PUBLIC-TRACK-MOON-SONG": "Apollo 12 impact seismogram, time-compressed 270x (real data)",
}

def tidy_lines(lines, k=9):
    keep = []
    for l in sorted(lines, key=lambda l: -l["dB"]):
        if all(abs(math.log2(l["f"] / q["f"])) > 0.03 for q in keep): keep.append(l)
        if len(keep) >= k: break
    return sorted(keep, key=lambda l: l["f"])

def short(lbl):
    if not lbl: return "partial (no table match)"
    for a, b in [("Crab Pulsar PSR B0531+21 rotation", "Crab pulsar"), ("Schumann F1, 7.83 Hz", "Schumann 7.83 Hz"), ("Schumann F2, 14.3 Hz", "Schumann 14.3"), ("Schumann F3, 20.8 Hz", "Schumann 20.8"),
                 ("Schumann F4, 27.3 Hz", "Schumann 27.3"), ("Schumann F5, 33.8 Hz", "Schumann 33.8"), ("5.82 Hz tone", "5.82 Hz tonic"), ("eq voice ", ""), ("interval inversion of ", "inv. of "),
                 ("PSR J1748-2446ad rotation", "PSR J1748-2446ad"), ("CMB TT peak-3 / peak-1 ratio on 5.82 Hz", "CMB peak-3 ratio"), ("CMB TT peak-2 / peak-1 ratio on 5.82 Hz", "CMB peak-2 ratio"),
                 ("Earth hum, lower published edge, 2 mHz", "Earth hum 2 mHz"), ("Earth hum, upper published edge, 7 mHz", "Earth hum 7 mHz"), ("Kepler-223 adjacent ratio 3:2 on 5.82 Hz", "Kepler-223 3:2"),
                 ("Kepler-223 adjacent ratio 4:3 on 5.82 Hz", "Kepler-223 4:3"), ("Solar p-mode envelope peak (nu_max)", "solar p-mode"), ("Earth spheroidal mode 0S2 (football mode)", "Earth mode 0S2"),
                 ("Earth spheroidal mode 0S0 (radial mode)", "Earth mode 0S0"), ("Perseus cluster black-hole pressure wave", "Perseus wave"), ("HI 21 cm hydrogen line", "HI 21 cm"),
                 (" about 6912.5 Hz", ""), ("mist/muon click carrier 3500 Hz", "muon-click carrier"), ("bubble cloud (mean of note pool / 2)", "bubble cloud"), ("(octave of voices-table row)", "")]:
        lbl = lbl.replace(a, b)
    import re
    lbl = re.sub(r"harmonica hole (\d+) (blow|draw) x(\d)", lambda m_: "harmonica h%s %s x%s" % m_.groups(), lbl)
    return lbl[:34]

PINGCOL = {"perc": "#ffd166", "mist": "#06d6a0", "decay": "#ef476f", "bubble": "#4cc9f0", "gate": "#8d99ae", "scan": "#f72585", "pulse": "#ffd166", "det": "#cfd8dc", "impact": "#ff9f1c"}

def events_for(name, dur):
    """(t, f, kind) markers drawn at their carrier frequency; all from generating code or detection."""
    ev = []; S = A["schedule"]
    if name.startswith("PUBLIC-COMPOSE-EQUATION"):
        ev += [(t, 2000, "perc") for t, acc in S["perc2000"]]
        ev += [(t, 3500, "mist") for t in S["mist3500"]]
        for k_, ts in S["decay1200"].items(): ev += [(t, 1200, "decay") for t in ts]
        for f_, ts in S["bubbles"].items(): ev += [(t, float(f_), "bubble") for t in ts]
    elif name == "PUBLIC-SYMPHONY": ev += [(float(k_), 256, "pulse") for k_ in range(1, 60)]
    elif name == "PUBLIC-STEM-MIST-12s": ev += [(t, 3500, "mist") for t in S["mist3500"] if t < dur]
    elif name == "PUBLIC-STEM-BUBBLES-12s":
        for f_, ts in S["bubbles"].items(): ev += [(t, float(f_), "bubble") for t in ts if t < dur]
    elif name == "PUBLIC-BAO-REWIND": ev += [(p["t"], p["f_Hz"], "scan") for p in A["bao"]["scan_pulses"]]
    elif name == "PUBLIC-TRACK-MOON-SONG": ev += [(900 / 270.0, 160, "impact")]
    return ev

def track_figure(name):
    sr, x = decode(name); m = x.mean(1); dur = len(m) / sr; r = M[name]
    t, fl, Sg = logspec(m, sr, fmin=(10 if name.startswith("PUBLIC-COMPOSE") else 20), fmax=20000); top = Sg.max(); fmax = min(20000, sr / 2 - 1)
    fig = plt.figure(figsize=(7.4, 10.2)); gs = fig.add_gridspec(3, 1, height_ratios=[10, 1.5, 2.3], hspace=0.13, left=0.1, right=0.72, top=0.925, bottom=0.04)
    ax = fig.add_subplot(gs[0]); ax.pcolormesh(t, fl, Sg, cmap="magma", vmin=top - 66, vmax=top - 3, shading="auto", rasterized=True)
    ax.set_yscale("log"); ax.set_ylim(fl[0], fmax); ax.set_xlim(0, dur); ax.set_ylabel("frequency (Hz, log)")
    ax.set_yticks([10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000]); ax.set_yticklabels(["10", "20", "50", "100", "200", "500", "1k", "2k", "5k", "10k", "20k"]); ax.tick_params(labelbottom=False)
    ev = events_for(name, dur); used = set()
    mk = {"pulse": "|", "perc": "v", "mist": "D", "decay": "o", "bubble": "*", "scan": "s", "impact": "P"}
    for tt, ff, kd in ev:
        ax.scatter([tt], [ff], marker=mk[kd], s={"bubble": 52, "decay": 60, "scan": 40, "impact": 80}.get(kd, 26), c=PINGCOL[kd], edgecolors="none", alpha=0.9, zorder=5); used.add(kd)
    # gate re-attacks (compose): integer seconds
    if name.startswith("PUBLIC-COMPOSE"):
        for s_ in range(1, int(dur)): ax.axvline(s_, color="#8d99ae", lw=0.25, alpha=0.35)
        ax.axvline(A["canon_delay_s"], color="#b5179e", lw=1.2, ls="--"); ax.text(A["canon_delay_s"] + 0.4, 12, "T/phi = 37.08 s: delayed canon (echo)", color="#e0aaff", fontsize=8, rotation=90, va="bottom")
        used.add("gate")
    if name == "PUBLIC-BAO-REWIND":
        for a_, b_, lab in [(0, 8, "REWIND\nsweep down"), (8, 10, "hold"), (10, 18, "REPLAY\nsweep up"), (18, 22, "residual scan\n(pings)")]:
            ax.axvline(a_, color="#ffffff", lw=0.5, alpha=0.5); ax.text((a_ + b_) / 2, 1200, lab, color="white", ha="center", fontsize=8, va="center")
        for pk_ in A["bao"]["peaks_post"][:6]:
            pass
    if name == "PUBLIC-TRACK-MOON-SONG": ax.text(900 / 270.0 + 0.2, 330, "LM impact, 3.33 s\n(22:17:17.7 UTC 1969-11-20)", color=PINGCOL["impact"], fontsize=8)
    if name == "PUBLIC-STEM-HARMONICA-12s":
        for a_ in range(0, 12, 4):
            ax.axvspan(a_, a_ + 2, color="#4cc9f0", alpha=0.07); ax.axvspan(a_ + 2, a_ + 4, color="#ef476f", alpha=0.07)
        ax.text(1, 25, "blow", color="#4cc9f0", fontsize=8); ax.text(3, 25, "draw", color="#ef476f", fontsize=8)
    # tonal labels on right
    lines = tidy_lines(r["lines"], 9); ys = []
    for l in lines:
        ax.plot([dur, dur * 1.012], [l["f"], l["f"]], color="#ffffff", lw=0.8, clip_on=False)
    # spread label y positions in log space
    pos = np.log10([l["f"] for l in lines]) if lines else []
    ypos = list(pos)
    for _ in range(80):
        for i in range(1, len(ypos)):
            if ypos[i] - ypos[i - 1] < 0.055: d = (0.055 - (ypos[i] - ypos[i - 1])) / 2; ypos[i - 1] -= d; ypos[i] += d
    for l, yp in zip(lines, ypos):
        lab = "%.1f Hz  %s" % (l["f"], short(l["label"]))
        ax.annotate(lab, xy=(dur * 1.012, l["f"]), xytext=(dur * 1.05, 10 ** yp), textcoords="data", fontsize=7.6, color="#ffd9a0" if l["label"] else "#9aa0aa", va="center", annotation_clip=False,
                    arrowprops=dict(arrowstyle="-", color="#777", lw=0.5), clip_on=False)
    ax.set_title(name.replace("PUBLIC-", "") + "  (" + ("%.0f s" % dur) + ")", loc="left", fontsize=13, fontweight="bold", pad=22)
    fig.text(0.1, 0.945, MEANING[name], fontsize=8.8, color="#cfd8dc")
    # onset strip
    t2, fx, det = onsets(m, sr)
    ax2 = fig.add_subplot(gs[1]); ax2.fill_between(t2, 0, np.clip(fx, 0, 1e9), color="#7aa2f7", lw=0); ax2.set_xlim(0, dur); ax2.set_ylim(0, max(8, np.percentile(fx, 99.7) * 1.4)); ax2.set_yticks([]); ax2.set_ylabel("onset\nstrength", fontsize=8)
    for tt, cen, st in det: ax2.plot([tt], [ax2.get_ylim()[1] * 0.93], marker="v", ms=3, color=PINGCOL["det"])
    ax2.set_xlabel("seconds", fontsize=8)
    # legend/stat box
    ax3 = fig.add_subplot(gs[2]); ax3.axis("off")
    names = {"perc": "percussion ping 2 kHz @ 1.58208 Hz", "mist": "muon-rate click 3.5 kHz @ 1.667 Hz", "decay": "decay click 1.2 kHz (seeded Poisson)", "bubble": "bubble onset (seeded random)",
             "scan": "BAO residual-scan ping", "impact": "Apollo 12 LM impact", "pulse": "1 Hz pulse, 59 of 59 onsets on whole seconds (measured)", "gate": "1 s gate re-attack (thin lines)"}
    hs = [Line2D([], [], marker=mk.get(k_, "|"), ls="", color=PINGCOL[k_], label=names[k_], ms=6) for k_ in ["perc", "mist", "decay", "bubble", "scan", "impact", "pulse", "gate"] if k_ in used]
    if hs: ax3.legend(handles=hs, loc="upper left", fontsize=7.5, frameon=False, ncol=1, bbox_to_anchor=(0, 1.0))
    mods = ", ".join("%.1f" % v for v in r["envelope_mod_peaks_Hz"][:3]) or "none"
    txt = ("peak %.2f dBFS | clipped (|x|>=0.999): %.4f%% | true peak %.2f dBFS\n"
           "power below 150 Hz: %.0f%% | 20-300 Hz beat peaks: %s Hz\n"
           "detected onsets: %d | x: seconds | colour: dB below max (63 dB range)") % (
           r["peak_dBFS"], r["samples_ge_0.999_pct"], r["true_peak_dBFS_4x"], r["below_150Hz_pct"], mods, len(det))
    ax3.text(0.0, 0.0, txt, transform=ax3.transAxes, fontsize=7.6, va="bottom", color="#cfd8dc", linespacing=1.5)
    fig.text(0.1, 0.012, CREDIT, fontsize=7, color="#7f8794")
    fig.savefig(os.path.join(HERE, "spectrogram-" + name.replace("PUBLIC-", "") + ".png"), dpi=150); plt.close(fig)
    return det

# ------------------------------------------------------------------ space maps
def ET_cents(f):
    n = 12 * math.log2(f / 440.0); return (n - round(n)) * 100
def positioned(): return [q for q in A["sources"] if q["ra_deg"] is not None]
def dist_m(q):
    if q.get("z"): return None
    return q["dist_pc"] * 3.0856775814913673e16
def dl_from_z(z, H0=67.9, Om=0.306):
    zz = np.linspace(0, z, 2001); Ez = np.sqrt(Om * (1 + zz) ** 3 + (1 - Om)); Dc = 299792.458 / H0 * np.trapezoid(1 / Ez, zz); return (1 + z) * Dc  # Mpc
for q in A["sources"]:
    if q.get("z"): q["dist_pc"] = dl_from_z(q["z"]) * 1e6; q["dist_source"] += "; luminosity distance computed here from z with flat LCDM H0=67.9, Om=0.306 (the cosmology stated in Abbott et al. 2016, PRL 116, 241102)"
SHORT = {"Crab pulsar PSR B0531+21": "Crab pulsar", "Vela pulsar PSR B0833-45": "Vela pulsar", "PSR J1748-2446ad (Terzan 5)": "J1748-2446ad", "PSR B1937+21": "B1937+21",
         "Kepler-223 (4 planets, 3:4:3:2 chain)": "Kepler-223", "NGC 1275 (centre of the Perseus cluster)": "NGC 1275 (Perseus)", "M42, Orion Nebula": "M42 Orion", "GW150914 (binary black-hole merger)": "GW150914"}
SCOL = {"Crab pulsar": "#ffd166", "Vela pulsar": "#06d6a0", "J1748-2446ad": "#ef476f", "B1937+21": "#f78c6b", "Kepler-223": "#4cc9f0", "NGC 1275 (Perseus)": "#b5179e", "M42 Orion": "#90be6d", "GW150914": "#e0e1dd"}
def xr(ra): return np.radians(180 - np.asarray(ra, float))   # RA increases to the left
def mollweide_axes(fig, rect, title=None):
    ax = fig.add_axes(rect, projection="mollweide"); ax.set_facecolor("#10151e"); ax.grid(True, color=GRID, lw=0.6)
    ax.set_xticks(np.radians([150, 120, 90, 60, 30, 0, -30, -60, -90, -120, -150])); ax.set_xticklabels(["%dh" % h for h in [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22]], fontsize=7.5, color="#9aa0aa")
    ax.tick_params(axis="y", labelsize=7.5, colors="#9aa0aa")
    if title: ax.set_title(title, fontsize=11, loc="left", pad=10)
    return ax
def galactic_plane():
    l = np.radians(np.linspace(0, 360, 721)); ra0, d0, ln = map(np.radians, (192.85948, 27.12825, 122.93192))
    sb = 0; cb = 1; sd = math.sin(d0) * sb + math.cos(d0) * cb * np.cos(ln - l)
    dec = np.arcsin(sd); y = cb * np.sin(ln - l); x = math.cos(d0) * sb - math.sin(d0) * cb * np.cos(ln - l)
    ra = (ra0 + np.arctan2(y, x)) % (2 * np.pi); return np.degrees(ra), np.degrees(dec)
def plot_gp(ax, mirror=False):
    ra, dec = galactic_plane(); o = np.argsort(ra); ra, dec = ra[o], dec[o]
    r = (360 - ra) if mirror else ra
    o = np.argsort(r); ax.plot(xr(r[o]), np.radians(dec[o]), color="#58617a", lw=0.9, ls=":", zorder=1)
def put_points(ax, mirror=False, resid=False, hollow=False, label=True, only=None):
    for q in positioned():
        nm = SHORT[q["name"]]; ra = (360 - q["ra_deg"]) if mirror else q["ra_deg"]
        cents = [ET_cents(f) for f in q["voice_Hz"]]; sz = 40
        if resid: sz = 30 + 6 * max(abs(c) for c in cents)
        kw = dict(s=sz, zorder=4)
        if hollow: ax.scatter(xr(ra), np.radians(q["dec_deg"]), facecolors="none", edgecolors="#ffffff", linewidths=1.4, marker="D", **kw)
        else: ax.scatter(xr(ra), np.radians(q["dec_deg"]), c=SCOL[nm], edgecolors="#000", linewidths=0.6, **kw)
        if label:
            ax.annotate(nm, (xr(ra), np.radians(q["dec_deg"])), xytext=(6, 5), textcoords="offset points", fontsize=7.8, color=SCOL[nm] if not hollow else "#ffffff", zorder=6)
def side_panel(fig, y0, h, title, lines):
    ax = fig.add_axes([0.06, y0, 0.88, h]); ax.axis("off"); ax.text(0, 1, title, fontsize=10, fontweight="bold", va="top")
    import textwrap
    lines = ["\n".join(textwrap.wrap(l, 112, subsequent_indent="      ")) if l.strip() else "" for l in lines]
    ax.text(0, 0.88, "\n".join(lines), fontsize=7.8, va="top", color="#cfd8dc", linespacing=1.45)

def fig_sky():
    fig = plt.figure(figsize=(7.4, 10.4)); ax = mollweide_axes(fig, [0.05, 0.50, 0.9, 0.42], "Where the sound sources are on the sky (our side, real data)")
    plot_gp(ax); put_points(ax)
    fig.text(0.06, 0.935, "Equatorial J2000, RA increasing to the left. Dotted = Galactic plane. Only published positions are plotted.", fontsize=8, color="#cfd8dc")
    ls = []
    for q in A["sources"]:
        pos = "RA %.3f deg, Dec %+.3f deg" % (q["ra_deg"], q["dec_deg"]) if q["ra_deg"] is not None else "no single position (90% region about 600 deg2, mostly southern sky)"
        d = q["dist_pc"]; dtxt = ("%.2f kpc" % (d / 1e3)) if d < 1e6 else ("%.0f Mpc" % (d / 1e6))
        ls.append("%s: %s; d = %s\n    sound: %s" % (SHORT[q["name"]], pos, dtxt, q["voice"]))
    side_panel(fig, 0.02, 0.45, "Plotted / not plotted", ls + ["", "SIDE PANEL, no sky position (not invented): " + "; ".join(n["name"].split(" (")[0] for n in A["not_on_sky"][:7]) + "."])
    fig.text(0.06, 0.005, CREDIT, fontsize=7, color="#7f8794"); fig.savefig(os.path.join(HERE, "space-sky-our-side.png"), dpi=150); plt.close(fig)

def ladder_items():
    it = [("Moon (mean distance)", 3.844e8, None, "#aaaaaa"), ("Sun (1 AU)", 1.495978707e11, None, "#ffcc00")]
    for q in A["sources"]:
        if q["dist_pc"]: it.append((SHORT[q["name"]], q["dist_pc"] * 3.0856775814913673e16, ((q["dist_lo_pc"] or q["dist_pc"]) * 3.0856775814913673e16, (q["dist_hi_pc"] or q["dist_pc"]) * 3.0856775814913673e16), SCOL[SHORT[q["name"]]]))
    it.append(("BAO sound horizon (a length, mock twin)", 147.05e6 * 3.0856775814913673e16, None, "#8d99ae"))
    return sorted(it, key=lambda t: t[1])
def fig_distance():
    fig, ax = plt.subplots(figsize=(7.4, 7.8)); it = ladder_items()
    for i, (n, d, err, c) in enumerate(it):
        ax.scatter([np.log10(d)], [i], c=c, s=60, zorder=3)
        if err and err[0] != err[1]: ax.plot([np.log10(err[0]), np.log10(err[1])], [i, i], color=c, lw=2, alpha=0.7)
        ax.text(np.log10(d) + 0.18, i, n + "  (%.3g m)" % d, va="center", fontsize=8, color=c)
    ax.set_yticks([]); ax.set_xlim(8, 31); ax.set_xlabel("log10 distance from Earth (metres); 1 pc = 3.09e16 m")
    ax.set_ylim(-1, len(it)); ax.grid(axis="x", color=GRID)
    ax.set_title("How far away each source is (published distances; bars are published ranges)", loc="left", fontsize=10.5)
    fig.text(0.02, 0.01, "NGC 1275: computed from z=0.017559 (flat LCDM H0=67.9, Om=0.306). BAO scale = ruler, not a place.", fontsize=7, color="#9aa0aa")
    fig.tight_layout(rect=[0, 0.03, 1, 1]); fig.savefig(os.path.join(HERE, "space-distance-ladder.png"), dpi=150); plt.close(fig)

def fig_3d():
    fig = plt.figure(figsize=(7.4, 7.6)); ax = fig.add_subplot(111, projection="3d"); ax.set_facecolor(BG)
    for q in [q for q in positioned() if q["dist_pc"] < 1e5]:
        r = math.log10(q["dist_pc"]) + 0.5; ra, de = map(math.radians, (q["ra_deg"], q["dec_deg"])); v = np.array([math.cos(de) * math.cos(ra), math.cos(de) * math.sin(ra), math.sin(de)]) * r
        c = SCOL[SHORT[q["name"]]]; ax.scatter(*v, c=c, s=55, depthshade=False); ax.plot([0, v[0]], [0, v[1]], [0, v[2]], color=c, lw=0.6, alpha=0.5); ax.text(*(v * 1.06), SHORT[q["name"]], color=c, fontsize=8)
    ax.scatter([0], [0], [0], c="#ffcc00", s=80, marker="o"); ax.text(0, 0, -0.5, "Sun / Earth", color="#ffcc00", fontsize=8)
    for lg in (2.5, 3.5, 4.5): 
        th = np.linspace(0, 2 * np.pi, 200); ax.plot((lg + 0.5) * np.cos(th), (lg + 0.5) * np.sin(th), 0 * th, color=GRID, lw=0.7)
        ax.text((lg + 0.5), 0, 0, "%.0f pc" % 10 ** lg, color="#7f8794", fontsize=7)
    for a_ in (ax.xaxis, ax.yaxis, ax.zaxis): a_.set_pane_color((0.06, 0.07, 0.1, 1)); a_._axinfo["grid"]["color"] = GRID
    ax.set_xlabel("x (toward RA 0h)"); ax.set_ylabel("y (RA 6h)"); ax.set_zlabel("z (north)"); ax.view_init(22, -60); ax.set_box_aspect((1, 1, 0.8))
    ax.set_title("3D: sky direction x log10(distance in pc) + 0.5\n(radius is LOG, not linear. Left out: NGC 1275 (79 Mpc, too far for this scale) and GW150914 (no point))", fontsize=9.5, loc="left")
    fig.text(0.02, 0.01, "Illustration of published positions and distances. No invented coordinates.", fontsize=7, color="#9aa0aa")
    fig.savefig(os.path.join(HERE, "space-3d-log-distance.png"), dpi=150); plt.close(fig)

def hyp_banner(fig, y=0.965): fig.text(0.5, y, "HYPOTHESIS layer: illustration, not data", ha="center", fontsize=12, color="#ff6b6b", fontweight="bold")
def fig_white():
    fig = plt.figure(figsize=(7.4, 10.4)); hyp_banner(fig)
    ax = mollweide_axes(fig, [0.05, 0.50, 0.9, 0.40], "WHITE-SIDE mirror of the same points (seen from behind: RA reversed)")
    plot_gp(ax, mirror=True); put_points(ax, mirror=True, resid=True, label=True)
    fig.text(0.06, 0.915, "Marker size grows with |difference from nearest 12-tone note| of that source's sound (cents). The tracks play exact values;\nthe difference is only vs equal temperament. Mirror rule: same direction, other side of the separating surface (no new position).", fontsize=7.6, color="#cfd8dc", va="top")
    ls = []
    for q in positioned():
        cs = ["%+.1f" % ET_cents(f) for f in q["voice_Hz"]]; ls.append("%s: residual vs nearest note (cents) %s  [sound %s Hz]" % (SHORT[q["name"]], ", ".join(cs), ", ".join("%.3f" % f for f in q["voice_Hz"])))
    ls += ["GW150914 (no point): " + ", ".join("%+.1f" % ET_cents(f) for f in A["sources"][-1]["voice_Hz"]) + " cents (140.0 and 150.0 Hz chirp ends)", "",
           "Negative quantities on this layer (computed from code):",
           "  voices played with sign -1 in the compose equation: %d of %d; sum of signed amplitudes %.2f (positive total %.2f, negative total %.2f)" % (A["polarity"]["n_neg"], A["polarity"]["n_neg"] + A["polarity"]["n_pos"], A["polarity"]["net_signed_A"], A["polarity"]["sum_A_pos"], A["polarity"]["sum_A_neg"]),
           "  BAO-REWIND residual slice: %.1f%% of pixels have negative z; the scan reads |z|, so negatives are folded onto positives" % (100 * A["bao"]["residual_slice"]["frac_negative_pixels"]),
           "  conjugate arm f x |psi| (Fibonacci): negative golden-ratio frequencies, residual vs nearest Fibonacci integer: %s Hz" % ", ".join("%+.4f" % c["resid_Hz"] for c in A["fib_conj"])]
    side_panel(fig, 0.02, 0.45, "What sits on the white-side layer (HYPOTHESIS)", ls); fig.text(0.06, 0.005, CREDIT, fontsize=7, color="#7f8794")
    fig.savefig(os.path.join(HERE, "space-white-side-mirror.png"), dpi=150); plt.close(fig)

def fig_overlay():
    fig = plt.figure(figsize=(7.4, 5.6)); hyp_banner(fig, 0.965)
    ax = mollweide_axes(fig, [0.03, 0.02, 0.94, 0.78], "OVERLAY: our side (filled) + white-side mirror (hollow), one figure")
    plot_gp(ax); put_points(ax, label=True)
    for q in positioned():
        r2 = 360 - q["ra_deg"]; ax.scatter(xr(r2), np.radians(q["dec_deg"]), facecolors="none", edgecolors="#fff", linewidths=1.3, marker="D", s=40, zorder=4)
        # link through the centre (atom-cross nucleus) as a straight line in map coordinates
        ax.plot([xr(q["ra_deg"]), xr(r2)], [np.radians(q["dec_deg"])] * 2, color="#777", lw=0.5, ls=":", zorder=2)
    ax.scatter([0], [0], marker="P", s=150, c="#ffcc00", edgecolors="#000", zorder=7); ax.annotate("atom-cross\ngravity nucleus\n(HYPOTHESIS)", (0, 0), xytext=(8, -26), textcoords="offset points", fontsize=7.5, color="#ffcc00")
    fig.text(0.04, 0.925, "Filled = our-side real positions. Hollow diamond = mirror (RA -> 24h - RA), the same point\nseen from the white side. Dotted = pairing through the centre.", fontsize=7.8, color="#cfd8dc", va="top")
    fig.savefig(os.path.join(HERE, "space-overlay-our-plus-white.png"), dpi=150); plt.close(fig)

def fig_stacked():
    fig, axs = plt.subplots(3, 1, figsize=(7.4, 9.4), sharex=True, gridspec_kw=dict(height_ratios=[4, 0.9, 4], hspace=0.08)); hyp_banner(fig, 0.975)
    def panel(ax, white):
        for q in positioned():
            nm = SHORT[q["name"]]; x = math.log10(q["dist_pc"]); cents = [ET_cents(f) for f in q["voice_Hz"]]
            if white: ax.scatter([x], [q["dec_deg"]], facecolors="none", edgecolors="#fff", marker="D", s=30 + 6 * max(abs(c) for c in cents), linewidths=1.3)
            else: ax.scatter([x], [q["dec_deg"]], c=SCOL[nm], s=55, edgecolors="#000", linewidths=0.6)
            ax.annotate(nm, (x, q["dec_deg"]), xytext=(6, 4), textcoords="offset points", fontsize=7.8, color="#fff" if white else SCOL[nm])
        ax.set_ylabel("declination (deg)"); ax.set_ylim(-60, 60); ax.set_xlim(2.2, 8.9); ax.grid(color=GRID, lw=0.5)
    panel(axs[0], True); axs[0].set_title("WHITE SIDE (mirror, size = residual vs nearest note)", loc="left", fontsize=10, color="#ffb3b3")
    axs[1].axis("off"); axs[1].text(0.5, 0.5, "separating surface  -  atom-cross gravity nucleus at the centre (HYPOTHESIS)", transform=axs[1].transAxes, ha="center", va="center", color="#ffcc00", fontsize=9)
    axs[1].plot([0.02, 0.98], [0.15, 0.15], transform=axs[1].transAxes, color="#ffcc00", lw=0.8); axs[1].plot([0.02, 0.98], [0.85, 0.85], transform=axs[1].transAxes, color="#ffcc00", lw=0.8, ls=":")
    panel(axs[2], False); axs[2].set_title("OUR SIDE (real positions)", loc="left", fontsize=10); axs[2].set_xlabel("log10 distance (pc)  [shared axis; GW150914 and NGC 1275 shown at d from z or published d_L]")
    fig.text(0.5, 0.945, "same coordinates on both sides, stacked on one distance axis", ha="center", fontsize=8, color="#cfd8dc"); fig.subplots_adjust(top=0.9, bottom=0.07, left=0.11, right=0.97)
    fig.savefig(os.path.join(HERE, "space-stacked-white-over-our.png"), dpi=150); plt.close(fig)

def fig_residuals():
    fig = plt.figure(figsize=(7.4, 11)); hyp_banner(fig, 0.975); gs = fig.add_gridspec(4, 1, height_ratios=[5, 2.2, 2.4, 2.4], hspace=0.55, top=0.93, bottom=0.04, left=0.4, right=0.95)
    ax = fig.add_subplot(gs[0]); R = sorted(A["et_residuals"], key=lambda r: r["cents"]); y = np.arange(len(R))
    ax.barh(y, [r["cents"] for r in R], color=["#ef476f" if r["cents"] < 0 else "#4cc9f0" for r in R]); ax.set_yticks(y); ax.set_yticklabels([("%s  %.2f Hz" % (r["name"].split(",")[0][:30], r["audible_Hz"])) for r in R], fontsize=6.6)
    ax.set_xlabel("cents from nearest 12-tone note (negative = flat)"); ax.set_title("1. Rounding-type residuals, every voices-table row\n(tracks play exact values; residual is vs equal temperament only)", loc="left", fontsize=9); ax.axvline(0, color="#fff", lw=0.5)
    ax = fig.add_subplot(gs[1]); C = A["fib_conj"]; ax.bar([str(c["fib"]) + "x|psi|" for c in C], [c["resid_Hz"] * 1000 for c in C], color="#b5179e"); ax.set_ylabel("mHz"); ax.set_title("2. Negative golden-ratio arm:\nf x |psi| minus nearest Fibonacci integer", loc="left", fontsize=9); ax.tick_params(axis="x", labelsize=7, rotation=20)
    ax = fig.add_subplot(gs[2]); P = A["polarity"]["voices"]; ax.bar([p["name"] for p in P], [p["s"] * p["A"] for p in P], color=["#ef476f" if p["s"] < 0 else "#4cc9f0" for p in P]); ax.set_ylabel("signed amplitude"); ax.tick_params(axis="x", labelsize=6, rotation=70)
    ax.set_title("3. Signs in the compose equation: net %.2f (+%.2f, -%.2f)\n72 Hz pair cancels exactly" % (A["polarity"]["net_signed_A"], A["polarity"]["sum_A_pos"], A["polarity"]["sum_A_neg"]), loc="left", fontsize=9)
    ax = fig.add_subplot(gs[3]); ax.axis("off"); b = A["bao"]["residual_slice"]; q = A["quantization_documented"]; m = A["mp3_vs_wav_compose"]
    ax.text(-0.62, 1, "4. Other computed residuals and sign folds\n"
        "- 16-bit quantization residual rms %.2e (about %.0f dBFS), documented in the residual search.\n"
        "- mp3 vs WAV master (compose): residual %.1f dBFS rms, SNR %.1f dB (computed here).\n"
        "- BAO-REWIND residual slice: %.1f%% of the %d pixels are negative; |z| folds them to positive in the scan.\n"
        "  Sum of |negative z| / sum |z| = %.3f; mean z = %.4f.\n"
        "- BAO-REWIND contrast floor: all 66 modes sit above the 0.85 floor, 0 clipped.\n"
        "Everything above is computed or measured; none is invented.\n"
        "Plotted on the white-side layer as HYPOTHESIS:\nthe claim is the mapping, not the numbers." % (q["rms_residual"], 20 * math.log10(q["rms_residual"]), m["resid_rms_dBFS"], m["SNR_dB"], 100 * b["frac_negative_pixels"], b["n_pixels"], b["sum_abs_negative_over_sum_abs"], b["mean_z"]),
        va="top", fontsize=7.8, color="#cfd8dc", linespacing=1.5)
    fig.savefig(os.path.join(HERE, "residuals-white-side-panel.png"), dpi=150); plt.close(fig)

def fig_static():
    fig = plt.figure(figsize=(7.4, 11.2)); gs = fig.add_gridspec(4, 1, height_ratios=[2.2, 2.4, 2.6, 2.2], hspace=0.5, top=0.92, bottom=0.04, left=0.27, right=0.96)
    fig.text(0.04, 0.965, "The 'broken bass speaker' buzz: measurements", fontsize=13, fontweight="bold"); fig.text(0.04, 0.945, "Not clipping. A 32.16 Hz beat between two equal-loudness low tones, plus very low-frequency content.", fontsize=9, color="#cfd8dc")
    sr, x = decode("PUBLIC-CHORD"); m = x[:, 0]
    sos = signal.butter(4, [20, 300], "bp", fs=sr, output="sos"); y = signal.sosfiltfilt(sos, m); env = np.abs(signal.hilbert(y)); t0 = 30.0; i0, i1 = int(t0 * sr), int((t0 + 0.30) * sr)
    ax = fig.add_subplot(gs[0]); tt = np.arange(i1 - i0) / sr * 1000; ax.plot(tt, y[i0:i1], color="#4cc9f0", lw=0.8); ax.plot(tt, env[i0:i1], color="#ffd166", lw=1.5); ax.plot(tt, -env[i0:i1], color="#ffd166", lw=1.5)
    ax.set_xlabel("milliseconds (CHORD, 0.3 s from t = 30 s)"); ax.set_title("1. 20-300 Hz band of CHORD: the envelope swells and dips repeatedly (dominant tone spacing 32.16 Hz = 31 ms)", loc="left", fontsize=8.8)
    ax = fig.add_subplot(gs[1])
    for nm, col in [("PUBLIC-CHORD", "#ffd166"), ("PUBLIC-SYMPHONY", "#4cc9f0"), ("PUBLIC-FORWARD-INVERSE", "#ef476f"), ("PUBLIC-COMPOSE-EQUATION", "#06d6a0")]:
        sr_, xx = decode(nm); mm = xx.mean(1); yy = signal.sosfiltfilt(sos, mm); e = signal.decimate(np.abs(signal.hilbert(yy)), 10); e = e - e.mean(); fe = np.fft.rfftfreq(len(e), 10 / sr_); E = np.abs(np.fft.rfft(e * np.hanning(len(e)))); sel = (fe > 0.5) & (fe < 60)
        ax.plot(fe[sel], 20 * np.log10(E[sel] / E[sel].max() + 1e-6), color=col, lw=1.1, label=nm.replace("PUBLIC-", ""), alpha=0.85)
    ax.axvline(32.16, color="#fff", ls="--", lw=0.8); ax.text(32.8, -6, "32.16 Hz = (7.83 - 5.82) x 16", fontsize=7.5); ax.set_ylim(-60, 3); ax.axvline(1, color="#888", ls=":", lw=0.6)
    ax.set_xlabel("modulation frequency of the loudness envelope (Hz)"); ax.set_ylabel("dB re strongest"); ax.legend(fontsize=7.5, frameon=False, loc="lower right"); ax.set_title("2. How the loudness wobbles (envelope spectrum, 20-300 Hz band)", loc="left", fontsize=9)
    ax = fig.add_subplot(gs[2]); nm_ = [n for n in TRACKS]; v = [M[n]["below_150Hz_pct"] for n in nm_]; o = np.argsort(v)
    ax.barh(range(len(nm_)), [v[i] for i in o], color="#7aa2f7"); ax.set_yticks(range(len(nm_))); ax.set_yticklabels([nm_[i].replace("PUBLIC-", "") for i in o], fontsize=7); ax.set_xlabel("% of signal power below 150 Hz")
    ax.set_title("3. Most tracks put most of their power where small speakers play little (typical, not measured here)", loc="left", fontsize=8.8)
    ax = fig.add_subplot(gs[3]); ax.axis("off"); rr = M["PUBLIC-CHORD"]
    mx = max(M[n]["peak_dBFS"] for n in TRACKS); nclip = sum(M[n]["samples_ge_1.0"] for n in TRACKS); pc = max(M[n]["samples_ge_0.999_pct"] for n in TRACKS)
    ax.text(0, 1, "4. Clipping check, all 16 decoded mp3 files (float decode, no clipping applied)\n"
        "- highest sample peak: %.2f dBFS; samples at or above full scale: %d; worst share of samples >= 0.999: %.5f%%\n"
        "- highest 4x-oversampled (inter-sample) peak: %.2f dBFS\n"
        "- the five 12 s solos decode to %.2f to %.2f dBFS here (the song guide's 0.0 to +0.1 was not reproduced in this float decode)\n"
        "- CHORD, SYMPHONY, FORWARD-INVERSE: the two loudest tones are 93.12 and 125.28 Hz (0 dB and %.1f / %.1f dB)\n"
        "  so those two alone beat to near zero loudness 32 times a second: a rough, fluttering buzz\n"
        "- COMPOSE: 15 Hz sine sits at 0 dB (equal to its loudest tone), 9.1%% of power is below 20 Hz, plus 41, 52, 56, 72 Hz tones\n"
        "  gated at 1 Hz and 1.5-2 kHz click trains; most speakers cannot play 15 Hz, they rattle instead\n"
        "Verdict: intentional design arithmetic (equal-level tones 32 Hz apart), not a clipping fault." % (mx, nclip, pc, max(M[n]["true_peak_dBFS_4x"] for n in TRACKS),
        min(M[n]["peak_dBFS"] for n in TRACKS if "12s" in n), max(M[n]["peak_dBFS"] for n in TRACKS if "12s" in n),
        [l["dB"] for l in M["PUBLIC-SYMPHONY"]["lines"] if abs(l["f"] - 125.28) < 0.1][0], [l["dB"] for l in M["PUBLIC-FORWARD-INVERSE"]["lines"] if abs(l["f"] - 93.12) < 0.1][0]), va="top", fontsize=7.4, color="#cfd8dc", linespacing=1.5)
    fig.savefig(os.path.join(HERE, "static-bass-buzz-diagnosis.png"), dpi=150); plt.close(fig)

def fig_everything():
    cols = plt.cm.tab20(np.linspace(0, 1, len(TRACKS))); S_all = {}
    for n in TRACKS:
        sr, x = decode(n); m = x.mean(1); S_all[n] = logspec(m, sr, nfft=4096, hop=1024, fmin=10, fmax=20000, nb=240)
    fig, ax = plt.subplots(figsize=(7.4, 9.6))
    for n, c in zip(TRACKS, cols):
        t, fl, Sg = S_all[n]; top = Sg.max(); Z = Sg - top; sel = Z > -28
        for j in range(0, len(t), 4):
            col = Z[:, j]; pk = signal.find_peaks(col, height=-28, distance=6)[0]
            ax.scatter(np.full(len(pk), t[j]), fl[pk], s=2.2, color=c, alpha=0.5, linewidths=0, rasterized=True)
    for n in ["PUBLIC-COMPOSE-EQUATION"]:
        for tt, ff, kd in events_for(n, 60): ax.scatter([tt], [ff], marker={"perc": "v", "mist": "D", "decay": "o", "bubble": "*"}[kd], s=14, c=PINGCOL[kd], edgecolors="none", alpha=0.9, zorder=5)
    for tt, ff, kd in events_for("PUBLIC-BAO-REWIND", 22): ax.scatter([tt], [ff], marker="s", s=22, c=PINGCOL["scan"], zorder=6)
    for tt, ff, kd in events_for("PUBLIC-SYMPHONY", 60): ax.scatter([tt], [ff], marker="|", s=24, c=PINGCOL["pulse"], zorder=6)
    ax.scatter([900 / 270.0], [160], marker="P", s=70, c=PINGCOL["impact"], zorder=7)
    ax.set_yscale("log"); ax.set_ylim(10, 20000); ax.set_xlim(0, 60); ax.set_xlabel("seconds from the start of each track (all 16 tracks overlaid)"); ax.set_ylabel("frequency (Hz, log)"); ax.grid(color=GRID, lw=0.4)
    ax.set_yticks([10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000]); ax.set_yticklabels(["10", "20", "50", "100", "200", "500", "1k", "2k", "5k", "10k"])
    hs = [Line2D([], [], marker="o", ls="", color=c, label=n.replace("PUBLIC-", "").replace("-12s", ""), ms=5) for n, c in zip(TRACKS, cols)]
    leg = ax.legend(handles=hs, fontsize=6.4, ncol=2, loc="upper center", bbox_to_anchor=(0.5, -0.09), frameon=False); ax.add_artist(leg)
    ax.set_title("Everything overlay: every strong tone ridge of every track (colour = track), pings on top", loc="left", fontsize=10)
    fig.text(0.02, 0.01, "Markers: yellow v 2 kHz ping, green D muon click, red o decay click, blue star bubble, pink square BAO scan ping, yellow | 1 Hz pulse, orange + Apollo impact. " + CREDIT, fontsize=5.8, color="#7f8794")
    fig.tight_layout(rect=[0, 0.025, 1, 1]); fig.savefig(os.path.join(HERE, "everything-overlay-time-frequency.png"), dpi=150); plt.close(fig)
    # stacked
    fig, axs = plt.subplots(len(TRACKS), 1, figsize=(7.4, 13.5), sharex=True)
    for ax, n in zip(axs, TRACKS):
        t, fl, Sg = S_all[n]; ax.pcolormesh(t, fl, Sg, cmap="magma", vmin=Sg.max() - 66, vmax=Sg.max() - 3, shading="auto", rasterized=True); ax.set_yscale("log"); ax.set_ylim(10, 20000); ax.set_yticks([100, 1000, 10000]); ax.set_yticklabels(["100", "1k", "10k"], fontsize=6)
        ax.text(0.005, 0.82, n.replace("PUBLIC-", ""), transform=ax.transAxes, fontsize=7, color="white", va="top", bbox=dict(facecolor="#000", alpha=0.45, pad=1.2, lw=0))
    axs[-1].set_xlim(0, 60); axs[-1].set_xlabel("seconds (shared time axis; each row scaled to its own loudest point)"); fig.suptitle("Everything stacked: time vs frequency, one row per track", fontsize=11, x=0.1, ha="left", y=0.995)
    fig.subplots_adjust(left=0.1, right=0.97, top=0.97, bottom=0.04, hspace=0.12); fig.savefig(os.path.join(HERE, "everything-stacked-time-frequency.png"), dpi=150); plt.close(fig)

def fig_yinyang():
    from scipy.ndimage import gaussian_filter
    rng = np.random.default_rng(7); N = 700; yy, xx = np.mgrid[-1:1:N * 1j, -1:1:N * 1j]
    def noise(beta, seed):
        r = np.random.default_rng(seed); k = np.fft.fftfreq(N)[:, None] ** 2 + np.fft.fftfreq(N)[None, :] ** 2; k[0, 0] = 1
        f = (r.standard_normal((N, N)) + 1j * r.standard_normal((N, N))) / k ** (beta / 4); n = np.real(np.fft.ifft2(f)); return (n - n.mean()) / n.std()
    disk = xx ** 2 + yy ** 2 <= 1; C1 = xx ** 2 + (yy - 0.5) ** 2 <= 0.25; C2 = xx ** 2 + (yy + 0.5) ** 2 <= 0.25
    our = disk & (((xx < 0) & ~C2) | ((xx >= 0) & C1)); white = disk & ~our
    # our side: filaments (ridges) on small scales, fading with distance from the nucleus into smooth uniform
    nz = noise(2.2, 3); ridge = np.exp(-(gaussian_filter(nz, 1.5) * 2.2) ** 2); r_ = np.sqrt(xx ** 2 + yy ** 2); web = ridge * np.exp(-(r_ / 0.42) ** 2) * 0.9 + 0.35
    img = np.zeros((N, N, 3)); img[:] = np.array(matplotlib.colors.to_rgb(BG))
    cm = plt.cm.Blues; img[our] = cm(0.25 + 0.6 * np.clip(web[our], 0, 1))[:, :3]
    # white side: fractal terrain; coastlines = contours of 1/f^3.2 noise at several levels
    fn = noise(3.4, 11); fn = gaussian_filter(fn, 0.8); land = fn > 0.2
    wimg = np.where(land[..., None], np.array([0.97, 0.97, 0.93]), np.array([0.80, 0.82, 0.84])); img[white] = wimg[white]
    fig, ax = plt.subplots(figsize=(7.4, 8.4)); ax.imshow(img, extent=[-1, 1, -1, 1], origin="lower", interpolation="bilinear")
    ax.contour(xx, yy, np.where(white, fn, np.nan), levels=[-0.8, -0.2, 0.2, 0.8], colors=["#9aa", "#778", "#334", "#556"], linewidths=0.6)
    th = np.linspace(0, 2 * np.pi, 400); ax.plot(np.cos(th), np.sin(th), color="#e6e6e6", lw=1.2)
    t_ = np.linspace(np.pi / 2, -np.pi / 2, 100); ax.plot(0.5 * np.cos(t_) * 1.0 * 0 + 0.5 * np.cos(t_ + np.pi) * -1 * 0, 0 * t_, lw=0)
    a1 = np.linspace(np.pi / 2, 3 * np.pi / 2, 100); a1 = np.linspace(-np.pi / 2, np.pi / 2, 100)
    ax.plot(0.5 * np.cos(np.linspace(np.pi / 2, -np.pi / 2, 100)), 0.5 + 0.5 * np.sin(np.linspace(np.pi / 2, -np.pi / 2, 100)), color="#ffffff", lw=1.5)
    ax.plot(-0.5 * np.cos(np.linspace(-np.pi / 2, np.pi / 2, 100)), -0.5 + 0.5 * np.sin(np.linspace(-np.pi / 2, np.pi / 2, 100)), color="#ffffff", lw=1.5)
    core_o, core_w = (-0.5, 0.0), (0.5, 0.0)
    for c, col in ((core_o, "#3a86ff"), (core_w, "#ff9f1c")): ax.scatter(*c, s=240, c=col, edgecolors="#fff", linewidths=1.2, zorder=6)
    ax.text(core_o[0], core_o[1] - 0.12, "our-side core", ha="center", fontsize=8, color="#fff", zorder=7, bbox=dict(fc="#000", alpha=0.45, lw=0, pad=1.5)); ax.text(core_w[0], core_w[1] - 0.12, "white-side core", ha="center", fontsize=8, color="#222", zorder=7, bbox=dict(fc="#fff", alpha=0.6, lw=0, pad=1.5))
    for tgt in (core_o, core_w):
        xs = np.linspace(0, tgt[0], 200)
        for ph, col in ((0, "#ffcc00"), (2.1, "#ff4d6d"), (4.2, "#06d6a0")):
            ax.plot(xs, 0.035 * np.sin(2 * np.pi * 6 * np.abs(xs) / 0.5 + ph) * np.abs(xs) / 0.5, color=col, lw=1.4, zorder=5)
    ax.scatter([0], [0], marker="P", s=330, c="#ffcc00", edgecolors="#000", linewidths=1, zorder=8); ax.text(0.04, 0.07, "gravity nucleus\n(atom cross)", fontsize=8, color="#000", zorder=9, bbox=dict(fc="#ffcc00", alpha=0.85, lw=0, pad=1.5))
    ax.text(-0.62, 0.78, "OUR SIDE\nstructured, uniform\nweb -> smooth at large scale", fontsize=8.5, color="#fff", ha="center", fontweight="bold", zorder=9, bbox=dict(fc="#08306b", alpha=0.7, lw=0, pad=2))
    ax.text(0.62, -0.78, "WHITE SIDE\nnatural, irregular, coastline-rough\nat every scale (pockets, dead ends)", fontsize=8.5, color="#111", ha="center", fontweight="bold", zorder=9, bbox=dict(fc="#fff", alpha=0.75, lw=0, pad=2))
    ax.set_xlim(-1.05, 1.05); ax.set_ylim(-1.05, 1.05); ax.set_aspect("equal"); ax.axis("off")
    fig.text(0.5, 0.965, "ILLUSTRATION (HYPOTHESIS), not data", ha="center", fontsize=13, color="#ff6b6b", fontweight="bold")
    fig.text(0.5, 0.012, "Interlocking halves. Three coloured strands = proposed double/triple entanglement links, nucleus to cores.\nOur side: web filamentary on small scales, homogeneous above about 70-80 h^-1 Mpc (Scrimgeour et al. 2012: 71+-8 to 81+-5).\nWhite side: coastline-like roughness at every scale (Mandelbrot 1967).\n" + CREDIT, ha="center", fontsize=6.8, color="#9aa0aa")
    fig.savefig(os.path.join(HERE, "illustration-interlocking-sides.png"), dpi=150, bbox_inches=None); plt.close(fig)

if __name__ == "__main__":
    import sys
    what = sys.argv[1:] or ["tracks"]
    if "space" in what:
        fig_sky(); fig_distance(); fig_3d(); fig_white(); fig_overlay(); fig_stacked(); fig_residuals()
    if "static" in what: fig_static()
    if "everything" in what: fig_everything()
    if "yinyang" in what: fig_yinyang()
    if "tracks" in what:
        dets = {}
        for n in TRACKS: dets[n] = track_figure(n); print("done", n, len(dets[n]))
