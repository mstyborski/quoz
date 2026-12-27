# Dźwięk dżingli kredka.mp3 i wycinanka.mp3 (utwory własne) z próbek prawdziwych instrumentów: bank FluidR3 GM (licencja MIT).
# Użycie: python3 reczne.py (potrzebne: fluidsynth, fluid-soundfont-gm, ffmpeg, numpy, mido). Chwile liter i finału = CUE w reczne.js.
import os, random, subprocess, tempfile
import mido
import numpy as np
from mido import Message

SR, BANK, TU = 44100, "/usr/share/sounds/sf2/FluidR3_GM.sf2", os.path.dirname(os.path.abspath(__file__))
random.seed(4); rng = np.random.default_rng(3)

def zagraj(kanaly, nuty, cc=()):
    """kanaly: {kanał: (instrument GM, panorama, głośność)}, nuty: (kanał, chwila, wysokość, siła, długość); drobne nierówności jak u człowieka"""
    ev = []
    for ch, (instr, pan, vol) in kanaly.items():
        if ch != 9: ev.append((0, Message("program_change", channel=ch, program=instr)))
        for nr, w in ((10, pan), (7, vol), (91, 60)): ev.append((0, Message("control_change", channel=ch, control=nr, value=w)))
    for ch, t, n, v, d in nuty:
        t = max(.02, t + random.gauss(0, .006)); v = max(1, min(127, int(v + random.gauss(0, 4))))
        ev += [(t, Message("note_on", channel=ch, note=n, velocity=v)), (t + d, Message("note_off", channel=ch, note=n))]
    ev += [(t, Message("control_change", channel=ch, control=c, value=v)) for ch, t, c, v in cc]
    ev.sort(key=lambda e: e[0])
    mf = mido.MidiFile(ticks_per_beat=1000); tr = mido.MidiTrack(); mf.tracks.append(tr); tr.append(mido.MetaMessage("set_tempo", tempo=1000000)); ost = 0
    for t, m in ev: k = round(t * 1000); tr.append(m.copy(time=k - ost)); ost = k
    tr.append(mido.MetaMessage("end_of_track", time=3000))
    with tempfile.TemporaryDirectory() as d:
        mf.save(d + "/x.mid")
        subprocess.run(["fluidsynth", "-ni", "-q", "-g", ".7", "-r", str(SR), "-o", "synth.reverb.room-size=.45", "-o", "synth.reverb.level=.5",
                        "-o", "synth.chorus.active=0", "-F", d + "/x.wav", BANK, d + "/x.mid"], check=True)
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", d + "/x.wav", "-af", "atrim=0:3.1,afade=t=out:st=2.35:d=0.75", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                             capture_output=True, check=True).stdout
    x = np.frombuffer(raw, "<f4").reshape(-1, 2).copy()
    return x / np.abs(x).max()

def pstryk(x, chwila, glos, fc):   # pstryknięcie palcami z krótkim odbiciem od ściany
    n = int(SR * .14); F = np.fft.rfft(rng.normal(size=n)); f = np.fft.rfftfreq(n, 1 / SR); t = np.arange(n) / SR
    s = np.fft.irfft(F * np.exp(-((np.log2(np.maximum(f, 1) / fc)) / .45) ** 2), n)
    s = s / np.abs(s).max() * (np.exp(-t / .012) + .18 * np.exp(-t / .05)) * 1.2 * glos; i = int(chwila * SR)
    x[i:i + n, 0] += s * .7; x[i:i + n, 1] += s
    for d, q in ((.023, .2), (.041, .13)): j = i + int(d * SR); x[j:j + n, 0] += s * q

def zapisz(x, nazwa):
    x = x * .16 / np.sqrt((x[:int(2.6 * SR)] ** 2).mean()); x = np.tanh(x * .9) / .9; x *= min(1, .9 / np.abs(x).max())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-", "-b:a", "160k", "-map_metadata", "-1", os.path.join(TU, nazwa)],
                   input=x.astype("<f4").tobytes(), check=True)

def akord(ch, t, nuty, v, d, odstep=.017): return [(ch, t + i * odstep, n, v - 2 * i, d) for i, n in enumerate(nuty)]

# Kredka: gwizd (0), gitara z nylonowymi strunami (1), kontrabas (2), pstryknięcia
nuty = [(0, .08, 74, 72, .26), (0, .40, 79, 78, .27), (0, .72, 81, 80, .27), (0, 1.04, 83, 86, .34), (0, 1.56, 83, 60, .09), (0, 1.66, 86, 92, 1.0)]
nuty += akord(1, .08, [43, 59], 72, .3) + akord(1, .24, [62], 45, .2) + akord(1, .40, [50, 59, 62], 66, .28) + akord(1, .72, [52, 60, 64], 70, .28)
nuty += akord(1, .88, [67], 46, .15) + akord(1, 1.04, [50, 60, 66], 76, .4) + akord(1, 1.66, [43, 50, 55, 59, 64, 67], 88, 1.3, .022)
nuty += [(2, .08, 31, 85, .3), (2, .72, 36, 80, .28), (2, 1.04, 38, 88, .3), (2, 1.66, 31, 98, 1.1), (9, .40, 37, 1, .1)]
x = zagraj({0: (78, 70, 84), 1: (24, 52, 120), 2: (32, 64, 105), 9: (0, 80, 90)}, nuty, [(0, 1.95, 1, 30), (0, 2.2, 1, 55)])
for t, g, fc in ((.40, .2, 1900), (1.04, .24, 2050), (1.345, .36, 1950), (1.50, .2, 2100)): pstryk(x, t, g, fc)
zapisz(x, "kredka.mp3")

# Wycinanka: marimba (0), skrzypce pizzicato (1), kontrabas (2), dwa klarnety (3, 4), klaśnięcia (9)
nuty = [(0, t, n, v, .5) for t, n, v in [(.08, 60, 88), (.31, 67, 52), (.42, 64, 90), (.65, 69, 54), (.76, 67, 94), (.99, 72, 58), (1.10, 74, 100),
                                         (1.70, 76, 100), (1.72, 72, 84), (1.74, 67, 80), (1.93, 79, 62), (2.04, 84, 66)]]
nuty += [(1, t, n, 88, .3) for t, n in [(.08, 48), (.42, 52), (.76, 53), (1.10, 55), (1.70, 48), (1.71, 64), (1.73, 67)]]
nuty += [(2, .08, 36, 92, .25), (2, .76, 41, 88, .25), (2, 1.10, 43, 96, .25), (2, 1.70, 36, 105, .9)]
nuty += [(9, 1.36, 39, 62, .1), (9, 1.365, 39, 48, .1), (9, 1.52, 39, 78, .1), (9, 1.527, 39, 54, .1), (3, 1.70, 67, 66, .9), (4, 1.70, 64, 60, .9)]
zapisz(zagraj({0: (12, 52, 120), 1: (45, 80, 112), 2: (32, 64, 108), 3: (71, 46, 70), 4: (71, 84, 62), 9: (0, 64, 80)}, nuty), "wycinanka.mp3")
