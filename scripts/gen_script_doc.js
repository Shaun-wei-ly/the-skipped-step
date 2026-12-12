/* 生成 01-企划/字幕台本-EN-ZH-v2.md（以 episode.js 为唯一数据源） */
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const root = path.resolve(__dirname, '..');
const src = fs.readFileSync(path.join(root, '02-讲习引擎-试作/js/episode.js'), 'utf8');
const ctx = { window: {}, String, console };
vm.createContext(ctx);
vm.runInContext(src + '\n;globalThis.__EP = EP;', ctx);
const EP = ctx.__EP;

const fmt = s => {
  const m = Math.floor(s / 60), r = (s % 60).toFixed(2).padStart(5, '0');
  return `${m}:${r}`;
};
const lines = [];
lines.push('# THE SKIPPED STEP · EP.01 字幕台本（EN / 中文双语）v2');
lines.push('');
lines.push('> 由 `02-讲习引擎-试作/js/episode.js` 自动生成，勿手改。');
lines.push('');
lines.push(`- 总时长：**${EP.duration.toFixed(1)} s**（${Math.floor(EP.duration / 60)}:${String(Math.round(EP.duration % 60)).padStart(2, '0')}）`);
lines.push(`- 帧率：${EP.fps} fps；总帧数 ${EP.duration * EP.fps}`);
lines.push('- 形式：无旁白；双语字幕（英文主行 + 中文副行）+ 板书公式 + 模型台动画');
lines.push('');
lines.push('## 章节结构');
lines.push('');
lines.push('| # | 时间 | 章节 | 副题 | 场景 | 板书 |');
lines.push('|---|------|------|------|------|------|');
for (const act of EP.acts) {
  const hud = act.hud;
  lines.push(`| ${hud ? hud.num : '—'} | ${fmt(act.t0)}–${fmt(act.t1)} | ${hud ? hud.title : '（标题/收尾）'} | ${hud ? hud.en : ''} | ${act.scene} | ${act.board || '—'} |`);
}
lines.push('');
lines.push('## 双语字幕');
lines.push('');
lines.push('| 时间 | 英文（主） | 中文（副） |');
lines.push('|------|------------|------------|');
for (const c of EP.cues) {
  const en = c.en.replace(/\|/g, '\\|');
  const zh = (c.zh || '').replace(/\|/g, '\\|');
  lines.push(`| ${fmt(c.t0)}–${fmt(c.t1)} | ${en} | ${zh} |`);
}
lines.push('');
lines.push('## 板书内容（含出现时间）');
lines.push('');
for (const key of Object.keys(EP.board)) {
  const b = EP.board[key];
  lines.push(`### ${key} · ${b.kicker}`);
  lines.push('');
  lines.push('| 时间 | 标签 | 内容 |');
  lines.push('|------|------|------|');
  for (const st of b.steps) {
    const body = st.type === 'text' ? st.text : '`' + st.tex + '`';
    lines.push(`| ${fmt(st.t0)} | ${st.label} | ${body} |`);
  }
  if (b.note) lines.push(`| ${fmt(b.note.t0)} | 脚注 | *${b.note.text}* |`);
  lines.push('');
}

const out = path.join(root, '01-企划/字幕台本-EN-ZH-v2.md');
fs.writeFileSync(out, lines.join('\n'), 'utf8');
console.log('written', out, lines.length, 'lines');
