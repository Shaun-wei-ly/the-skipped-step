# -*- coding: utf-8 -*-
"""
make_score.py — EP.01 原创配乐 v3（A 打底 + B 中段 + C 收尾，8:20，按 10 个 act 卡点）

设计
- 不用任何采样/音源库，全部 numpy/scipy 合成：felt piano / warm pad / string ensemble /
  marimba / harp / bell / shaker / rim，避免版权问题，并且能精确对齐 act 边界。
- 调性：D 大调（局部 Lydian/Mixolydian 色彩）；速度随段落 80–91 BPM，每段小节数取整，
  使段落起点落在小节线上。
- 结构：P/H/Q 为 A 段（晨光极简），B/C/R/S 为 B 段（好奇律动），Tau/End 为 C 段（温暖昂扬）。
- 混音：干声 + 合成 IR 混响（全局 send），高通 24 Hz，峰值归一，再由 ffmpeg loudnorm 到 -20 LUFS。

输出
- 03-成片/audio/score-v3.wav（48 kHz / 16-bit 立体声）
- 03-成片/audio/score-report.json（每段 RMS / 频谱重心）
"""
import json
import os
import wave

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve

SR = 48000
DUR = 500.0
N = int(SR * DUR)
rng = np.random.default_rng(20261212)

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
OUT_DIR = os.path.join(PROJ, "03-成片", "audio")
os.makedirs(OUT_DIR, exist_ok=True)

# ---------------------------------------------------------------- 基础
PC = {'C': 0, 'C#': 1, 'D': 2, 'D#': 3, 'E': 4, 'F': 5, 'F#': 6,
      'G': 7, 'G#': 8, 'A': 9, 'A#': 10, 'B': 11}


def midi(name):
    """'D4' -> 62"""
    if isinstance(name, int):
        return name
    name = name.strip()
    if len(name) >= 3 and name[1] in '#b':
        pc = PC[name[:2]]
        octv = int(name[2:])
    else:
        pc = PC[name[0]]
        octv = int(name[1:])
    return (octv + 1) * 12 + pc


# 和弦音高（中音区，pad 用）；根音单独给
CH = {
    'Dadd9': [midi('D3'), midi('A3'), midi('E4'), midi('F#4')],
    'D':     [midi('D3'), midi('A3'), midi('D4'), midi('F#4')],
    'A':     [midi('E3'), midi('A3'), midi('C#4'), midi('E4')],
    'A/C#':  [midi('C#3'), midi('A3'), midi('E4'), midi('A4')],
    'Asus':  [midi('A3'), midi('D4'), midi('E4'), midi('A4')],
    'Bm7':   [midi('B3'), midi('D4'), midi('F#4'), midi('A4')],
    'Bm':    [midi('B2'), midi('F#3'), midi('B3'), midi('D4')],
    'Gadd9': [midi('G3'), midi('B3'), midi('D4'), midi('A4')],
    'G':     [midi('G3'), midi('B3'), midi('D4'), midi('G4')],
    'D/F#':  [midi('F#3'), midi('A3'), midi('D4'), midi('F#4')],
    'Em7':   [midi('E3'), midi('G3'), midi('B3'), midi('D4')],
    'F#m7':  [midi('F#3'), midi('A3'), midi('C#4'), midi('E4')],
}
ROOT = {
    'Dadd9': 38, 'D': 38, 'A': 45, 'A/C#': 37, 'Asus': 45,
    'Bm7': 35, 'Bm': 35, 'Gadd9': 43, 'G': 43, 'D/F#': 42,
    'Em7': 40, 'F#m7': 42,
}

# 旋律动机（D 大调；bar, beat, 时值(拍), MIDI）
PH = {
    'P': [(0, 0, 3.0, 74), (0, 3, 1.0, 78), (1, 0, 2.0, 81), (1, 3, 3.0, 76)],
    'A': [(0, 0, 2.0, 74), (0, 2, 1.0, 76), (0, 3, 1.0, 78),
          (1, 0, 2.0, 81), (1, 2, 1.0, 78), (1, 3, 1.0, 76),
          (2, 0, 1.5, 74), (2, 2, 1.0, 78), (2, 3, 1.0, 81),
          (3, 0, 2.0, 83), (3, 2, 2.0, 81),
          (4, 0, 2.0, 74), (4, 2, 1.0, 76), (4, 3, 1.0, 78),
          (5, 0, 2.0, 81), (5, 2, 1.0, 78), (5, 3, 1.0, 76),
          (6, 0, 1.5, 78), (6, 2, 1.0, 74), (6, 3, 1.0, 71),
          (7, 0, 4.0, 74)],
    'B': [(0, 0, 2.0, 81), (0, 2, 1.0, 79), (0, 3, 1.0, 78),
          (1, 0, 2.0, 76), (1, 2, 1.0, 78), (1, 3, 1.0, 76),
          (2, 0, 1.5, 74), (2, 2, 1.0, 76), (2, 3, 1.0, 78),
          (3, 0, 2.0, 76), (3, 2, 2.0, 74),
          (4, 0, 2.0, 78), (4, 2, 1.0, 76), (4, 3, 1.0, 74),
          (5, 0, 2.0, 71), (5, 2, 1.0, 74), (5, 3, 1.0, 76),
          (6, 0, 1.5, 78), (6, 2, 1.0, 76), (6, 3, 1.0, 74),
          (7, 0, 4.0, 74)],
}

# 段落（t0/t1 与 episode.js 完全一致；bars 取整，bpm=240*bars/时长）
SECTIONS = [
    dict(id='P', t0=0.0, t1=18.0, bars=6,
         prog=['Dadd9', 'Gadd9', 'Dadd9', 'A', 'Gadd9', 'Dadd9'],
         pad_every=2, pad_level=0.75, arp='none', bass=False,
         shaker=0.0, shaker_start=0, rim=0.0, rim_start=0,
         strings=None, mel=[('P', 'piano', 2, 0.28, 0)], build=0, dyn=0.85),
    dict(id='H', t0=18.0, t1=72.0, bars=20,
         prog=['Dadd9', 'A/C#', 'Bm7', 'Gadd9'],
         pad_every=2, pad_level=0.70, arp='piano4', bass=True,
         shaker=0.24, shaker_start=6, rim=0.0, rim_start=0,
         strings=('pad', 0.20, 12),
         mel=[('A', 'piano', 4, 0.30, 0), ('B', 'piano', 13, 0.25, 0)],
         build=0, dyn=0.95),
    dict(id='Q', t0=72.0, t1=142.0, bars=26,
         prog=['Dadd9', 'Gadd9', 'Bm7', 'A'],
         pad_every=2, pad_level=0.68, arp='piano8', bass=True,
         shaker=0.28, shaker_start=2, rim=0.10, rim_start=8,
         strings=('pad', 0.22, 16),
         mel=[('A', 'piano', 2, 0.30, 0), ('B', 'piano', 12, 0.28, 0)],
         build=5, dyn=1.0),
    dict(id='T', t0=142.0, t1=252.0, bars=41,
         prog=['Dadd9', 'Bm7', 'Gadd9', 'A'],
         pad_every=2, pad_level=0.62, arp='sparse', bass=False,
         shaker=0.12, shaker_start=14, rim=0.0, rim_start=0,
         strings=('pad', 0.16, 28),
         mel=[('A', 'piano', 3, 0.24, 0), ('B', 'piano', 24, 0.22, 0)],
         build=4, dyn=0.82),
    dict(id='B', t0=252.0, t1=312.0, bars=22,
         prog=['Gadd9', 'A', 'F#m7', 'Bm7'],
         pad_every=2, pad_level=0.66, arp='piano8', bass=True,
         shaker=0.32, shaker_start=2, rim=0.14, rim_start=4,
         strings=('pad', 0.18, 14),
         mel=[('A', 'piano', 2, 0.30, 0), ('B', 'piano', 12, 0.27, 0)],
         marimba=True, pluck=False, build=4, dyn=1.0),
    dict(id='C', t0=312.0, t1=362.0, bars=19,
         prog=['Dadd9', 'A/C#', 'Bm7', 'Gadd9'],
         pad_every=2, pad_level=0.68, arp='piano8', bass=True,
         shaker=0.36, shaker_start=2, rim=0.16, rim_start=4,
         strings=('pad', 0.20, 9),
         mel=[('A', 'marimba', 2, 0.34, -12)],
         marimba=True, pluck=True, build=4, dyn=1.02),
    dict(id='R', t0=362.0, t1=404.0, bars=16,
         prog=['Bm7', 'Gadd9', 'D/F#', 'A'],
         pad_every=2, pad_level=0.66, arp='piano8', bass=True,
         shaker=0.30, shaker_start=1, rim=0.12, rim_start=4,
         strings=('pad', 0.22, 6),
         mel=[('B', 'piano', 2, 0.28, 0), ('A', 'piano', 8, 0.28, 0)],
         marimba=True, pluck=False, build=4, dyn=1.02),
    dict(id='S', t0=404.0, t1=452.0, bars=18,
         prog=['G', 'D/F#', 'Em7', 'A'],
         pad_every=2, pad_level=0.66, arp='piano8', bass=True,
         shaker=0.38, shaker_start=1, rim=0.18, rim_start=3,
         strings=('pad', 0.28, 8),
         mel=[('A', 'piano', 2, 0.32, 0), ('B', 'piano', 10, 0.30, 0)],
         marimba=True, pluck=True, build=4, dyn=1.05),
    dict(id='Tau', t0=452.0, t1=484.0, bars=12,
         prog=['Bm7', 'Gadd9', 'D', 'A'],
         pad_every=2, pad_level=0.68, arp='piano8', bass=True,
         shaker=0.26, shaker_start=2, rim=0.07, rim_start=4,
         strings=('full', 0.40, 0),
         mel=[('A', 'strings', 1, 0.34, 0), ('B', 'strings', 8, 0.30, 0)],
         marimba=False, pluck=True, build=3, dyn=1.08),
    dict(id='End', t0=484.0, t1=500.0, bars=6,
         prog=['Gadd9', 'A', 'Dadd9', 'Dadd9', 'Dadd9', 'Dadd9'],
         pad_every=2, pad_level=0.72, arp='none', bass=False,
         shaker=0.0, shaker_start=0, rim=0.0, rim_start=0,
         strings=('pad', 0.34, 0),
         mel=[('A', 'piano', 0, 0.26, 0)], build=0, dyn=0.95),
]
for s in SECTIONS:
    s['bpm'] = 240.0 * s['bars'] / (s['t1'] - s['t0'])
    s['beat'] = 60.0 / s['bpm']
    s['bar'] = 4.0 * s['beat']

# ---- v4 smooth overrides ----
STR_LEVEL = {'P': 0.0, 'H': 0.15, 'Q': 0.19, 'T': 0.14, 'B': 0.17,
             'C': 0.19, 'R': 0.21, 'S': 0.25, 'Tau': 0.30, 'End': 0.26}
for s in SECTIONS:
    s['arp'] = 'none'
    s['marimba'] = False
    s['pluck'] = False
    s['shaker'] = 0.0
    s['rim'] = 0.0
    s['build'] = 0
    s['strings'] = ('pad', STR_LEVEL[s['id']], 0)
    s['soft_arp'] = s['id'] in ('Q', 'B', 'S', 'Tau')
    s['mel'] = [(p, inst, b0, v * 0.85, tr - 12) for (p, inst, b0, v, tr) in s['mel']]

# 小节内使用的和弦（个别段落后半换和声）
PROG2 = {
    'Q': ['D/F#', 'Gadd9', 'Em7', 'A'],
    'B': ['G', 'A', 'D', 'D'],
    'C': ['D', 'A', 'G', 'Dadd9'],
    'R': ['Bm7', 'Gadd9', 'D', 'A'],
    'S': ['G', 'A', 'Dadd9', 'Dadd9'],
}


# ---------------------------------------------------------------- 合成音色
def _norm(x, peak=1.0):
    m = np.max(np.abs(x))
    return x if m < 1e-9 else x * (peak / m)


def _apply_release(env, n_hold):
    """在 n_hold 之后做释放（指数/线性混合）"""
    if n_hold >= len(env):
        return env
    rel = np.ones(len(env))
    tail = np.linspace(1.0, 0.0, len(env) - n_hold) ** 1.5
    rel[n_hold:] = tail
    return env * rel


def piano_note(f0, dur, vel, bright=1.0):
    L = int((dur + 0.9) * SR)
    t = np.arange(L) / SR
    y = np.zeros(L)
    B = 0.00022
    for k in range(1, 14):
        fk = f0 * k * np.sqrt(1.0 + B * k * k)
        if fk > SR * 0.42:
            break
        amp = (1.0 / k ** 2.0) * np.exp(-k * 0.06) * (bright if k > 2 else 1.0)
        tau = 3.1 / (1.0 + 0.30 * k)
        ph = rng.uniform(0, 2 * np.pi)
        y += amp * np.exp(-t / tau) * np.sin(2 * np.pi * fk * t + ph)
    y *= (1.0 - np.exp(-t / 0.006))
    y *= np.exp(-t / 8.0)
    # 止音器释放
    y = _apply_release(y, int(dur * SR))
    # 弱击槌噪声
    nz = rng.standard_normal(int(0.012 * SR))
    nz *= np.exp(-np.arange(len(nz)) / (0.003 * SR))
    nz = np.convolve(nz, np.ones(12) / 12, mode='same') * 0.010 * bright
    y[:len(nz)] += nz
    return _norm(y) * vel


def pad_note(f0, dur, vel):
    L = int((dur + 2.2) * SR)
    t = np.arange(L) / SR
    y = np.zeros(L)
    for det in (-0.003, 0.0, 0.003):
        for k, amp in ((1, 1.0), (2, 0.28), (3, 0.12), (4, 0.05)):
            fk = f0 * k * (1.0 + det)
            ph = rng.uniform(0, 2 * np.pi)
            y += amp / k ** 0.7 * np.sin(2 * np.pi * fk * t + ph)
    # 慢起音 + 极缓慢呼吸
    atk = 2.4
    env = 1.0 - np.exp(-t / atk)
    env *= 1.0 + 0.06 * np.sin(2 * np.pi * 0.05 * t + 1.0)
    y *= env
    y = _apply_release(y, int(dur * SR))
    return _norm(y) * vel


def string_note(f0, dur, vel, vib=4.2):
    L = int((dur + 1.8) * SR)
    t = np.arange(L) / SR
    y = np.zeros(L)
    for det in (-0.003, 0.0, 0.003):
        for k, amp in ((1, 1.0), (2, 0.45), (3, 0.22), (4, 0.10), (5, 0.05), (6, 0.02)):
            fk = f0 * k * (1.0 + det)
            ph = rng.uniform(0, 2 * np.pi)
            beta = 0.22 if k < 4 else 0.12
            fm = np.sin(2 * np.pi * vib * t + ph)
            y += amp / k ** 1.15 * np.sin(2 * np.pi * fk * t + beta * fm + ph)
    atk = 0.85
    env = 1.0 - np.exp(-t / atk)
    env *= 1.0 + 0.05 * np.sin(2 * np.pi * 0.12 * t)
    y *= env
    y = _apply_release(y, int(dur * SR))
    return _norm(y) * vel


def marimba_note(f0, dur, vel):
    L = int((dur + 0.7) * SR)
    t = np.arange(L) / SR
    y = np.zeros(L)
    for k, amp, tau in ((1, 1.0, 0.55), (3.9, 0.42, 0.20), (9.2, 0.16, 0.09), (16.3, 0.06, 0.045)):
        y += amp * np.exp(-t / tau) * np.sin(2 * np.pi * f0 * k * t + rng.uniform(0, 2 * np.pi))
    y *= (1.0 - np.exp(-t / 0.0015))
    y = _apply_release(y, int(dur * SR))
    return _norm(y) * vel


def harp_note(f0, dur, vel):
    L = int((dur + 1.1) * SR)
    t = np.arange(L) / SR
    y = np.zeros(L)
    for k, amp, tau in ((1, 1.0, 1.4), (2, 0.42, 0.75), (3, 0.22, 0.45), (4, 0.11, 0.3), (5, 0.05, 0.2)):
        y += amp * np.exp(-t / tau) * np.sin(2 * np.pi * f0 * k * t + rng.uniform(0, 2 * np.pi))
    y *= (1.0 - np.exp(-t / 0.002))
    y = _apply_release(y, int(dur * SR))
    return _norm(y) * vel


def bell_note(f0, dur, vel):
    L = int((dur + 2.6) * SR)
    t = np.arange(L) / SR
    y = np.zeros(L)
    for ratio, amp, tau in ((1.0, 1.0, 1.9), (2.76, 0.5, 1.2), (5.4, 0.22, 0.7),
                            (8.93, 0.10, 0.45), (13.3, 0.04, 0.3)):
        y += amp * np.exp(-t / tau) * np.sin(2 * np.pi * f0 * ratio * t + rng.uniform(0, 2 * np.pi))
    y *= (1.0 - np.exp(-t / 0.002))
    y = _apply_release(y, int(dur * SR))
    return _norm(y) * vel


def shaker(dur, vel):
    L = int((dur + 0.12) * SR)
    t = np.arange(L) / SR
    nz = rng.standard_normal(L)
    sos = butter(2, [2500, 11000], btype='bandpass', fs=SR, output='sos')
    nz = sosfilt(sos, nz)
    env = np.exp(-t / 0.045) * (1.0 - np.exp(-t / 0.002))
    return _norm(nz * env) * vel


def rim(dur, vel):
    L = int((dur + 0.09) * SR)
    t = np.arange(L) / SR
    tone = np.sin(2 * np.pi * 1750 * t) * np.exp(-t / 0.025)
    nz = rng.standard_normal(L) * np.exp(-t / 0.012)
    sos = butter(2, 900, btype='highpass', fs=SR, output='sos')
    nz = sosfilt(sos, nz)
    return _norm(tone * 0.7 + nz * 0.5) * vel


def bass_note(f0, dur, vel):
    L = int((dur + 0.7) * SR)
    t = np.arange(L) / SR
    y = np.sin(2 * np.pi * f0 * t) * np.exp(-t / 0.9)
    y += 0.35 * np.sin(2 * np.pi * 2 * f0 * t) * np.exp(-t / 0.55)
    y += 0.12 * np.sin(2 * np.pi * 3 * f0 * t) * np.exp(-t / 0.35)
    y *= (1.0 - np.exp(-t / 0.004))
    y = _apply_release(y, int(dur * SR))
    return _norm(y) * vel


# ---------------------------------------------------------------- 调度
dry = np.zeros((N, 2), dtype=np.float32)
wet_send = np.zeros((N, 2), dtype=np.float32)
SEND = {'piano': 0.18, 'pad': 0.30, 'strings': 0.34, 'marimba': 0.20, 'harp': 0.22,
        'bell': 0.45, 'shaker': 0.06, 'rim': 0.08, 'bass': 0.05}


def add(t, sig, pan, gain, bus, inst):
    """把单声道音符写入立体声总线"""
    L = len(sig)
    s = int(round(t * SR))
    if s >= N:
        return
    if s + L > N:
        sig = sig[:N - s]
        L = len(sig)
    if L <= 0:
        return
    p = max(-1.0, min(1.0, pan))
    ang = (p + 1.0) * np.pi / 4.0
    gL, gR = np.cos(ang), np.sin(ang)
    v = (sig * gain).astype(np.float32)
    dry[s:s + L, 0] += v * gL
    dry[s:s + L, 1] += v * gR
    w = v * SEND[inst]
    wet_send[s:s + L, 0] += w * gL
    wet_send[s:s + L, 1] += w * gR


def chord_tones(chord, lo=55, hi=86):
    base = CH[chord]
    out = []
    for m in base:
        for octv in range(-2, 3):
            x = m + 12 * octv
            if lo <= x <= hi:
                out.append(x)
    return sorted(set(out))


ARP_PAT = {
    'piano4': [0, 2, 1, 3],
    'piano8': [0, 1, 2, 3, 4, 3, 2, 1],
    'sparse': [0, 2, 1, 3],
}


def schedule_pad(chord, t, dur, level):
    notes = CH[chord]
    for i, m in enumerate(notes):
        pan = -0.45 + 0.9 * (i / max(1, len(notes) - 1))
        add(t, pad_note(midi_to_hz(m), dur, 0.22 * level), pan, 0.55, 'pad', 'pad')


def schedule_strings_chord(chord, t, dur, level, octave=12):
    notes = [m + octave for m in CH[chord][-3:]]
    for i, m in enumerate(notes):
        pan = -0.55 + 1.1 * (i / max(1, len(notes) - 1))
        add(t, string_note(midi_to_hz(m), dur, 0.20 * level), pan, 0.55, 'strings', 'strings')


def schedule_arp(t, beat, bar_beat, chord, kind, level, dyn, bar_idx):
    tones = chord_tones(chord, 55, 84)
    if not tones:
        return
    if kind == 'sparse':
        for j, off in enumerate((0, 1, 2, 3)):
            m = tones[(j * 2 + bar_idx) % len(tones)]
            add(t + off * beat, piano_note(midi_to_hz(m), 1.5 * beat, 0.16 * level * dyn),
                -0.18, 0.62, 'piano', 'piano')
        return
    pat = ARP_PAT.get(kind, ARP_PAT['piano8'])
    n = len(pat)
    step = 0.5 if n == 8 else 1.0
    for j, idx in enumerate(pat):
        m = tones[(idx + bar_idx) % len(tones)]
        vel = (0.30 if j % 2 == 0 else 0.24) * level * dyn
        pan = -0.25 + 0.5 * ((j % 4) / 3.0)
        add(t + j * step * beat, piano_note(midi_to_hz(m), 1.2 * beat, vel), pan, 0.55, 'piano', 'piano')


def schedule_marimba(t, beat, chord, level, dyn, bar_idx):
    tones = chord_tones(chord, 74, 98)
    if not tones:
        return
    pat = [0, 2, 1, 3, 2, 0, 3, 1]
    for j, idx in enumerate(pat):
        v = (0.30 if j % 2 == 0 else 0.20) * level * dyn
        m = tones[(idx + 2 * bar_idx) % len(tones)]
        add(t + j * 0.5 * beat, marimba_note(midi_to_hz(m), 0.9 * beat, v),
            0.24 + 0.12 * ((j % 3) - 1), 0.5, 'marimba', 'marimba')


def schedule_harp(t, beat, chord, level, dyn, bar_idx):
    tones = chord_tones(chord, 62, 90)
    if not tones:
        return
    pat = [0, 1, 2, 3, 4, 3, 2, 1]
    for j, idx in enumerate(pat):
        if j % 2 == 1 and bar_idx % 2 == 1:
            continue
        m = tones[(idx + bar_idx) % len(tones)]
        add(t + j * 0.5 * beat, harp_note(midi_to_hz(m), 1.0 * beat, 0.15 * level * dyn),
            -0.32, 0.52, 'harp', 'harp')


def schedule_bass(t, beat, chord, level, dyn):
    m = ROOT[chord]
    for off, vel in ((0.0, 0.22), (2.0, 0.15)):
        add(t + off * beat, bass_note(midi_to_hz(m), 1.35 * beat, vel * level * dyn),
            0.02, 0.55, 'bass', 'bass')


def midi_to_hz(m):
    return 440.0 * (2.0 ** ((m - 69) / 12.0))


def schedule_melody(sec, phrase, inst, start_bar, vel, transpose):
    beat, bar = sec['beat'], sec['bar']
    for (bo, bt, dur, m) in PH[phrase]:
        if start_bar + bo >= sec['bars']:
            continue
        t = sec['t0'] + (start_bar + bo) * bar + bt * beat
        if t >= sec['t1'] - 0.1:
            continue
        midi_n = m + transpose
        f = midi_to_hz(midi_n)
        if inst == 'piano':
            sig = piano_note(f, dur * beat, vel * sec['dyn'])
            add(t, sig, 0.0, 0.62, 'piano', 'piano')
        elif inst == 'marimba':
            sig = marimba_note(f, dur * beat, vel * sec['dyn'])
            add(t, sig, 0.22, 0.55, 'marimba', 'marimba')
        elif inst == 'strings':
            sig = string_note(f, dur * beat, vel * sec['dyn'])
            add(t, sig, 0.0, 0.62, 'strings', 'strings')


def section_chord(sec, b):
    # 个别段落后半换和声
    if sec['id'] in PROG2 and b >= sec['bars'] // 2:
        p = PROG2[sec['id']]
        return p[b % len(p)]
    p = sec['prog']
    return p[b % len(p)]


def schedule_block_chord(chord, t, dur, level):
    notes = CH[chord]
    for i, m in enumerate(notes):
        add(t + i * 0.045, piano_note(midi_to_hz(m), dur, 0.15 * level, bright=0.45),
            -0.32 + 0.64 * i / max(1, len(notes) - 1), 0.50, 'piano', 'piano')


def schedule_slow_arp(t, beat, chord, level, dyn, bar_idx):
    tones = chord_tones(chord, 50, 79)
    if len(tones) < 3:
        return
    pat = [0, 2, len(tones) - 1, 1]
    for j, idx in enumerate(pat):
        m = tones[(idx + bar_idx) % len(tones)]
        add(t + j * 2.0 * beat,
            piano_note(midi_to_hz(m), 2.2 * beat, 0.10 * level * dyn, bright=0.45),
            -0.15, 0.50, 'piano', 'piano')


def schedule_bass_sustain(t, bar, chord, level, dyn):
    f = midi_to_hz(ROOT[chord] + 12)
    add(t, bass_note(f, 2.0 * bar, 0.26 * level * dyn), 0.0, 0.40, 'bass', 'bass')


def schedule_shimmer(chord, t, dur, level):
    top = CH[chord][-1] + 12
    for m, pan in ((top, 0.32), (top + 7, -0.32)):
        add(t, pad_note(midi_to_hz(m), dur, 0.055 * level), pan, 0.45, 'pad', 'pad')

def schedule_section(sec):
    t0, beat, bar = sec['t0'], sec['beat'], sec['bar']
    dyn = sec['dyn']
    for b in range(sec['bars']):
        chord = section_chord(sec, b)
        t = t0 + b * bar
        if b % 2 == 0:
            schedule_pad(chord, t, 2 * bar + 1.4, sec['pad_level'])
            if b % 4 == 0:
                schedule_block_chord(chord, t, 2 * bar + 0.8, 0.85 * dyn)
            if sec['bass']:
                schedule_bass_sustain(t, bar, chord, 1.0, dyn)
            if b % 4 == 0:
                schedule_shimmer(chord, t, 4 * bar + 1.0, 0.9)
        if sec['strings'] and sec['strings'][1] > 0 and b % 2 == 0:
            frac = b / max(1, sec['bars'] - 1)
            lvl = sec['strings'][1] * (0.8 + 0.45 * frac)
            schedule_strings_chord(chord, t, 2 * bar + 1.8, lvl, octave=12)
        if sec.get('soft_arp') and b % 2 == 1:
            schedule_slow_arp(t, beat, chord, 0.8, dyn, b)
    for (phrase, inst, bar0, vel, tr) in sec['mel']:
        schedule_melody(sec, phrase, inst, bar0, vel, tr)


# ---------------------------------------------------------------- 全局点缀
def accent(t, m, vel, inst='bell', dur=1.2):
    f = midi_to_hz(m)
    sig = bell_note(f, dur, vel) if inst == 'bell' else piano_note(f, dur, vel)
    bus = 'bell' if inst == 'bell' else 'piano'
    add(t, sig, 0.0, 0.7, bus, bus)


# 关键卡点
ACCENTS = []


def build_all():
    for sec in SECTIONS:
        schedule_section(sec)
    for (t, m, v) in ACCENTS:
        accent(t, m, v)


# ---------------------------------------------------------------- 混响
def make_ir(seconds=3.0):
    L = int(seconds * SR)
    t = np.arange(L) / SR
    ir = rng.standard_normal((L, 2))
    # 预延迟
    pre = int(0.022 * SR)
    ir[:pre] = 0.0
    # 带通：去掉极低频与刺耳高频，保留温暖空间
    sos = butter(2, [140.0, 9000.0], btype='bandpass', fs=SR, output='sos')
    ir = sosfilt(sos, ir, axis=0)
    env = np.exp(-t / 0.52)
    ir *= env[:, None]
    ir /= np.sqrt(np.sum(ir ** 2, axis=0, keepdims=True)) + 1e-9
    return ir.astype(np.float32)


def convolve_ola(x, ir, chunk=480000):
    n, m = len(x), len(ir)
    out = np.zeros(n + m - 1, dtype=np.float32)
    for s in range(0, n, chunk):
        seg = x[s:s + chunk]
        c = fftconvolve(seg, ir, mode='full').astype(np.float32)
        out[s:s + len(c)] += c
    return out[:n]


def apply_reverb():
    ir = make_ir()
    wet = np.zeros_like(wet_send)
    for ch in range(2):
        wet[:, ch] = convolve_ola(wet_send[:, ch], ir[:, ch])
    return wet


# ---------------------------------------------------------------- 主流程
def highpass(x, fc=24.0):
    sos = butter(2, fc, btype='highpass', fs=SR, output='sos')
    return sosfilt(sos, x, axis=0).astype(np.float32)


def main():
    print('synthesis...', flush=True)
    build_all()
    print('reverb...', flush=True)
    wet = apply_reverb()
    print('mix...', flush=True)
    mix = dry + wet * 0.56
    # 低通去掉“电子/点式”的尖亮，高通去掉低频泥
    sos = butter(2, 12000, btype='lowpass', fs=SR, output='sos')
    mix = sosfilt(sos, mix, axis=0).astype(np.float32)
    mix = highpass(mix, 26.0)
    # 首尾淡入淡出
    fi = int(1.0 * SR)
    mix[:fi] *= np.linspace(0, 1, fi)[:, None]
    fo = int(3.0 * SR)
    mix[-fo:] *= np.linspace(1, 0, fo)[:, None] ** 1.5
    # 峰值归一（留 2 dB 余量，loudnorm 会再处理）
    peak = float(np.max(np.abs(mix)))
    mix = mix * (0.74 / max(peak, 1e-9))
    out = (np.clip(mix, -1, 1) * 32767).astype(np.int16)
    out_path = os.path.join(OUT_DIR, 'score-v4.wav')
    wavfile.write(out_path, SR, out)
    print('written', out_path, 'peak(before norm)=%.3f' % peak)

    # 分段统计报告
    rep = {'duration_s': DUR, 'sample_rate': SR,
           'sections': [], 'total_rms_dbfs': round(float(20 * np.log10(np.sqrt(np.mean(mix ** 2)) + 1e-9)), 1)}
    for sec in SECTIONS:
        a, b = int(sec['t0'] * SR), int(sec['t1'] * SR)
        seg = mix[a:b].mean(axis=1)
        rms = float(np.sqrt(np.mean(seg ** 2)))
        w = np.hanning(len(seg))
        X = np.abs(np.fft.rfft(seg * w))
        f = np.fft.rfftfreq(len(seg), 1 / SR)
        cent = float((X * f).sum() / (X.sum() + 1e-9))
        bands = {}
        for name, (lo, hi) in {'sub': (20, 80), 'low': (80, 250), 'mid': (250, 2000),
                               'high': (2000, 6000), 'air': (6000, 20000)}.items():
            m = (f >= lo) & (f < hi)
            bands[name] = round(float(X[m].sum() / (X.sum() + 1e-9)), 3)
        rep['sections'].append({'id': sec['id'], 't0': sec['t0'], 't1': sec['t1'],
                                'bpm': round(sec['bpm'], 2),
                                'rms_dbfs': round(float(20 * np.log10(rms + 1e-9)), 1),
                                'centroid_hz': round(float(cent), 1),
                                'bands': {k: round(float(v), 3) for k, v in bands.items()}})
    with open(os.path.join(OUT_DIR, 'score-report-v4.json'), 'w', encoding='utf-8') as f:
        json.dump(rep, f, ensure_ascii=False, indent=2)
    for s in rep['sections']:
        print(f"  {s['id']:>3} {s['t0']:>5.0f}-{s['t1']:<5.0f} bpm={s['bpm']:>5.2f} "
              f"rms={s['rms_dbfs']:>5.1f}dB centroid={s['centroid_hz']:>6.0f}Hz")
    print('total rms dBFS', rep['total_rms_dbfs'])


if __name__ == '__main__':
    main()




