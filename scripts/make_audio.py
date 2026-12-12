# -*- coding: utf-8 -*-
"""
make_audio.py — 为《The Brachistochrone》垂直切片合成极简环境声
无旁白：低频 drone + 空气噪声 + 章节切换的 soft swell + 收尾淡出
输出：03-成片/audio/ambient.wav（48kHz / stereo / 16bit）
"""
import os
import wave

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
OUT = os.path.join(PROJ, "03-成片", "audio", "ambient.wav")
DUR = 500.0
SR = 48000
rng = np.random.default_rng(20261206)


def adsr(n, a=0.02, d=0.3, s=0.6, r=1.2):
    env = np.ones(n)
    na, nd, nr = int(a * SR), int(d * SR), int(r * SR)
    na, nd, nr = min(na, n), min(nd, n), min(nr, n)
    if na > 0:
        env[:na] *= np.linspace(0, 1, na) ** 2
    if nd > 0:
        env[na:na + nd] *= np.linspace(1, s, len(env[na:na + nd]))
    env[na + nd:n - nr] = s
    if nr > 0:
        env[-nr:] *= np.linspace(1, 0, nr) ** 2
    return env


def lowpass(x, cutoff, order=2):
    """简单一阶/二阶低通（频域实现，避免 scipy 依赖）"""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    H = 1.0 / (1.0 + (f / cutoff) ** (2 * order)) ** 0.5
    return np.fft.irfft(X * H, n=len(x))


def main():
    n = int(DUR * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)

    # 1) 低频 drone：D2 + A2 + D3，缓慢呼吸
    for freq, amp, lfo in [(73.42, 0.14, 0.061), (110.00, 0.09, 0.043), (146.83, 0.05, 0.077)]:
        mod = 0.65 + 0.35 * np.sin(2 * np.pi * lfo * t + freq)
        out += amp * mod * np.sin(2 * np.pi * freq * t)
        # 轻微失谐增加厚度
        out += 0.35 * amp * mod * np.sin(2 * np.pi * (freq * 1.003) * t + 0.7)

    # 2) 空气噪声：布朗噪声低通
    w = rng.normal(0, 1, n)
    brown = np.cumsum(w)
    brown = brown / (np.abs(brown).max() + 1e-9)
    air = lowpass(brown, 900)
    air = air / (np.abs(air).max() + 1e-9)
    swell = 0.55 + 0.45 * np.sin(2 * np.pi * 0.021 * t - 1.2)
    out += 0.035 * air * swell

    # 3) 极低音量的高频空气（像房间底噪）
    hiss = rng.normal(0, 1, n)
    hiss = lowpass(hiss, 5200, order=2) - lowpass(hiss, 2200, order=2)
    out += 0.006 * hiss

    # 4) 章节切换的 soft swell（低频 sine 扫频 + 衰减）
    for at, base, amp in [(18.0, 55, 0.09), (72.0, 49, 0.10), (142.0, 46, 0.11),
                          (252.0, 43, 0.11), (312.0, 40, 0.12), (362.0, 37, 0.12),
                          (404.0, 34, 0.13), (452.0, 31, 0.14), (484.0, 27, 0.16)]:
        dur = 3.2
        m = int(dur * SR)
        tt = np.arange(m) / SR
        env = np.exp(-tt / 1.1) * (1 - np.exp(-tt / 0.06))
        f0 = base * (1 + 0.25 * np.exp(-tt / 0.5))
        phase = 2 * np.pi * np.cumsum(f0) / SR
        s = np.sin(phase) * env * amp
        i0 = int(at * SR)
        i1 = min(n, i0 + m)
        out[i0:i1] += s[:i1 - i0]

    # 5) 收尾：最后 4 秒淡出；开头 2 秒淡入
    fi = int(2.0 * SR)
    fo = int(4.0 * SR)
    out[:fi] *= np.linspace(0, 1, fi) ** 1.5
    out[-fo:] *= np.linspace(1, 0, fo) ** 1.5

    # 归一化
    out = np.tanh(out * 1.2) * 0.55
    peak = np.abs(out).max()
    out = out / max(peak, 1e-9) * 0.32

    # 立体声：轻微去相关
    left = out.copy()
    right = np.roll(out, int(0.011 * SR)) * 0.98
    stereo = np.stack([left, right], axis=1)
    pcm = np.clip(stereo * 32767, -32768, 32767).astype(np.int16)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with wave.open(OUT, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())

    rms = float(np.sqrt((stereo ** 2).mean()))
    print(f"OK {OUT}  {DUR:.0f}s  RMS {rms:.3f}  peak {np.abs(stereo).max():.3f}")


if __name__ == "__main__":
    main()

