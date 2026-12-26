# Dźwięk krótkiego dżingla (krotki.mp3), utwór własny liczony od zera: cztery nuty marimby na litery Q, U, O, Z,
# potem dwa akordy zamykające. Użycie: python3 krotki.py (potrzebne numpy i ffmpeg). Chwile zdarzeń = CUES w krotki.html.
import os, subprocess
import numpy as np

SR, DL = 44100, 3.0
LITERY, AKORD, KONIEC = [0.10, 0.35, 0.60, 0.85], 1.10, 1.60
rng = np.random.default_rng(7)
mix = np.zeros((int(SR * DL), 2))
hz = lambda m: 440 * 2 ** ((m - 69) / 12)

def dodaj(x, t, glos=1.0, pan=0.0):
    i = int(t * SR); x = x[: len(mix) - i] * glos
    mix[i:i + len(x), 0] += x * np.cos((pan + 1) * np.pi / 4); mix[i:i + len(x), 1] += x * np.sin((pan + 1) * np.pi / 4)

def czas(d): return np.arange(int(SR * d)) / SR

def marimba(m, d=0.9):
    t, f = czas(d), hz(m)
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / .22) + .32 * np.sin(2 * np.pi * 3.93 * f * t) * np.exp(-t / .05) + .1 * np.sin(2 * np.pi * 9.2 * f * t) * np.exp(-t / .018)
    return x * np.minimum(1, t / .002)

def dzwonek(m, d=1.4):
    t, f = czas(d), hz(m)
    return np.sin(2 * np.pi * f * t + 1.6 * np.exp(-t / .12) * np.sin(2 * np.pi * 3.5 * f * t)) * np.exp(-t / .38) * np.minimum(1, t / .002)

def deta(m, d):   # miękka „trąbka”: harmoniczne gasnące z numerem, jasność opada w czasie
    t, f = czas(d), hz(m)
    x = sum(np.sin(2 * np.pi * f * k * t * (1 + dt)) / k ** 1.25 * np.exp(-t * k * .9) for k in range(1, 11) for dt in (-.0015, .0015))
    return x * np.minimum(1, t / .012) * np.minimum(1, (d - t) / .09)

def bas(m, d):
    t, f = czas(d), hz(m)
    return (np.sin(2 * np.pi * f * t) + .35 * np.sin(4 * np.pi * f * t)) * np.exp(-t / .35) * np.minimum(1, t / .005) * np.minimum(1, (d - t) / .05)

def stopa():
    t = czas(.3); return np.sin(2 * np.pi * (48 * t + 5.5 * (1 - np.exp(-t / .03)))) * np.exp(-t / .09)

def pstryk():     # pstryknięcie palcami: krótki szum w paśmie ok. 2 kHz
    n = int(SR * .12); F = np.fft.rfft(rng.normal(size=n)); f = np.fft.rfftfreq(n, 1 / SR)
    x = np.fft.irfft(F * np.exp(-((np.log2(np.maximum(f, 1) / 2100)) / .55) ** 2), n); t = np.arange(n) / SR
    return x / np.abs(x).max() * np.exp(-t / .018)

for k, (t, m) in enumerate(zip(LITERY, [67, 72, 76, 81])):
    dodaj(marimba(m), t, .5, -.45 + .3 * k); dodaj(marimba(m - 12), t, .2, -.45 + .3 * k)
for t in (LITERY[1], LITERY[3], AKORD + .25): dodaj(pstryk(), t, .42, .25)
for t in (LITERY[0], LITERY[2], AKORD, KONIEC): dodaj(stopa(), t, .6)
dodaj(bas(48, .3), LITERY[0], .4); dodaj(bas(45, .3), LITERY[2], .4)
for k, m in enumerate([65, 69, 72, 76]): dodaj(deta(m, .3), AKORD, .085, -.5 + .33 * k)          # F/G
dodaj(bas(43, .4), AKORD, .5); dodaj(marimba(84), AKORD, .3)
for k, m in enumerate([64, 67, 72, 74, 79]): dodaj(deta(m, .75), KONIEC, .085, -.6 + .3 * k)      # C z noną
dodaj(bas(36, 1.0), KONIEC, .55); dodaj(bas(48, 1.0), KONIEC, .25)
for k, m in enumerate([84, 88, 91, 96]): dodaj(dzwonek(m), KONIEC + .045 * k, .13, -.3 + .2 * k)

pogl = np.zeros_like(mix)                                                                          # krótkie echo pomieszczenia
for d, g in ((.031, .16), (.047, .13), (.071, .1), (.103, .07), (.149, .05)):
    n = int(d * SR); pogl[n:] += mix[:-n, ::-1] * g
mix += pogl
mix *= np.minimum(1, (DL - np.arange(len(mix)) / SR) / .25)[:, None]
mix = np.tanh(mix * 1.25); mix *= .89 / np.abs(mix).max()
cel = os.path.join(os.path.dirname(os.path.abspath(__file__)), "krotki.mp3")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", "-", "-b:a", "192k", "-map_metadata", "-1", cel],
               input=(mix * 32767).astype("<i2").tobytes(), check=True)
