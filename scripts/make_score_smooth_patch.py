# -*- coding: utf-8 -*-
"""把 make_score.py 派生为 make_score_smooth.py：去掉点式/打击/拨弦，改成持续型氛围配乐"""
import io, re, os

HERE = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(HERE, 'make_score.py')
dst = os.path.join(HERE, 'make_score_smooth.py')
s = io.open(src, encoding='utf-8').read()

# 1) 输出文件名
s = s.replace("'score-v3.wav'", "'score-v4.wav'")
s = s.replace("'score-report.json'", "'score-report-v4.json'")

# 2) 混响更长
s = s.replace("def make_ir(seconds=2.6):", "def make_ir(seconds=3.4):")

# 3) 更柔和的钢琴/弦乐/pad 音色
s = s.replace('(1.0 / k ** 1.85) * np.exp(-k * 0.05) * (bright if k > 2 else 1.0)',
              '(1.0 / k ** 2.1) * np.exp(-k * 0.08) * (bright if k > 2 else 1.0)')
s = s.replace('nz = np.convolve(nz, np.ones(12) / 12, mode=\'same\') * 0.02 * bright',
              'nz = np.convolve(nz, np.ones(12) / 12, mode=\'same\') * 0.008 * bright')
s = s.replace('y *= (1.0 - np.exp(-t / 0.0035))', 'y *= (1.0 - np.exp(-t / 0.006))')
s = s.replace('for det in (-0.004, 0.0, 0.004):\n        for k, amp in ((1, 1.0), (2, 0.35), (3, 0.16), (4, 0.07), (5, 0.03)):',
              'for det in (-0.003, 0.0, 0.003):\n        for k, amp in ((1, 1.0), (2, 0.28), (3, 0.12), (4, 0.05)):')
s = s.replace('    atk = 1.6\n    env = 1.0 - np.exp(-t / atk)',
              '    atk = 2.4\n    env = 1.0 - np.exp(-t / atk)')
s = s.replace('    for det in (-0.006, 0.0, 0.006):\n        for k, amp in ((1, 1.0), (2, 0.52), (3, 0.30), (4, 0.16), (5, 0.09), (6, 0.05)):',
              '    for det in (-0.003, 0.0, 0.003):\n        for k, amp in ((1, 1.0), (2, 0.45), (3, 0.22), (4, 0.10), (5, 0.04)):')
s = s.replace('    atk = 0.45\n    env = 1.0 - np.exp(-t / atk)',
              '    atk = 0.85\n    env = 1.0 - np.exp(-t / atk)')
s = s.replace('def string_note(f0, dur, vel, vib=4.7):', 'def string_note(f0, dur, vel, vib=4.2):')

# 4) 段落覆盖：去掉 all 点式/打击/拨弦/build；弦乐铺满；旋律降八度
anchor = "for s in SECTIONS:\n    s['bpm'] = 240.0 * s['bars'] / (s['t1'] - s['t0'])\n    s['beat'] = 60.0 / s['bpm']\n    s['bar'] = 4.0 * s['beat']\n"
override = anchor + """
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
"""
s = s.replace(anchor, override)

# 5) 替换 schedule_section 整段
start = s.index('def schedule_section(sec):')
end = s.index('# ---------------------------------------------------------------- 全局点缀')
new_block = '''def schedule_block_chord(chord, t, dur, level):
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
    f = midi_to_hz(ROOT[chord])
    add(t, bass_note(f, 2.0 * bar, 0.35 * level * dyn), 0.0, 0.42, 'bass', 'bass')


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
        if sec['strings'] and sec['strings'][1] > 0 and b % 2 == 0:
            frac = b / max(1, sec['bars'] - 1)
            lvl = sec['strings'][1] * (0.8 + 0.45 * frac)
            schedule_strings_chord(chord, t, 2 * bar + 1.8, lvl, octave=12)
        if sec.get('soft_arp') and b % 2 == 1:
            schedule_slow_arp(t, beat, chord, 0.8, dyn, b)
    for (phrase, inst, bar0, vel, tr) in sec['mel']:
        schedule_melody(sec, phrase, inst, bar0, vel, tr)


'''
s = s[:start] + new_block + s[end:]

# 6) 去掉所有点缀
s = re.sub(r'ACCENTS = \[[^\]]*\]\n', 'ACCENTS = []\n', s, flags=re.S)

# 7) 混音：更多混响、加低通、稍低峰值
s = s.replace('mix = dry + wet * 0.42', 'mix = dry + wet * 0.56')
s = s.replace('    # 轻微高频空气 + 低频收紧\n    mix = highpass(mix, 24.0)',
              '    # 低通去掉“电子/点式”的尖亮，高通去掉低频泥\n'
              '    sos = butter(2, 8200, btype=\'lowpass\', fs=SR, output=\'sos\')\n'
              '    mix = sosfilt(sos, mix, axis=0).astype(np.float32)\n'
              '    mix = highpass(mix, 26.0)')
s = s.replace('mix = mix * (0.80 / max(peak, 1e-9))', 'mix = mix * (0.74 / max(peak, 1e-9))')

io.open(dst, 'w', encoding='utf-8').write(s)
print('written', dst, len(s), 'chars')
