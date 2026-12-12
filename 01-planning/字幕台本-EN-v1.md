# 字幕台本 v1 · THE SKIPPED STEP — EP.01 "The Brachistochrone"

> 104 秒垂直切片。英文出镜；无旁白。字幕是唯一"讲述"层，公式与动画承担逻辑。
> 阅读节奏：每条 2.5–4.5 秒；强调词用 *…* 标记（渲染为金色）。
> 时间码 = 成片时间（30fps）。

---

## 刻度

| # | 时间码 | 字幕 | 板书 | 舞台 |
|---|---|---|---|---|
| 1 | 00:00–00:07 | —（标题卡） | — | 摆线缓慢生长；粒子；A/B 两点 |
| 2 | 00:08–00:12 | A bead slides from *A* to *B*, without friction. | B1 出现：TIME, NOT DISTANCE `T[y] = ∫ ds/v` | 三条候选路径开始生长 |
| 3 | 00:12–00:16 | Which path takes the *least time*? | B2：SPEED FROM FALLING `v = √(2gy)` | 摆线路径完成；标签 |
| 4 | 00:16–00:20 | Every curve gets a number — its *travel time*. | B3：完整泛函 `T[y] = ∫₀ˣ¹ √(1+y′²)/√(2gy) dx` | 赛跑开始：直线珠子 vs 摆线珠子 |
| 5 | 00:21–00:25 | Time is a *functional*. Minimize it. | 旁注：Minimize T over all curves y(x). | 赛跑结束：T=0.81s（摆线）vs 1.01s（直线） |
| 6 | 00:27–00:31 | Perturb the path: y → y + ε η. | C1：FIRST VARIATION `δT = ∫(∂L/∂y δy + ∂L/∂y′ δy′)dx` | 基线与扰动路径；δy 箭头 |
| 7 | 00:31–00:35 | At the minimum, the *first variation* vanishes. | C2：INTEGRATE BY PARTS | 微扰幅度增大再收敛 |
| 8 | 00:36–00:39 | Integrate by parts: the *boundary term* dies. | C2 完整行：`= ∫(∂L/∂y − d/dx ∂L/∂y′) δy dx` | δT = 0 读数出现 |
| 9 | 00:40–00:44 | What remains is the *Euler–Lagrange equation*. | C3：`d/dx(∂L/∂y′) − ∂L/∂y = 0` | 停留在 E-L 公式（舞台保持扰动曲线） |
| 10 | 00:44–00:47 | A second-order ODE. Most textbooks stop here. | 同上（高亮 "second-order"） | 镜头略推近板书 |
| 11 | 00:49–00:53 | But notice: L does not depend explicitly on x. | D1：A SECOND-ORDER ODE（同上式） | 珠子开始沿摆线循环滑动 |
| 12 | 00:54–00:58 | Then one derivative vanishes — and the equation integrates once. | D2：`d/dx(L − y′∂L/∂y′) = ∂L/∂x` | 四个读数出现：y, y′, L, L−y′L_y′ |
| 13 | 00:58–01:02 | That first integral is the *Beltrami identity*. | D3：`L − y′∂L/∂y′ = const`（金色） | 示波图出现：三个量在变，一个量平 |
| 14 | 01:03–01:07 | L − y′ ∂L/∂y′ = constant. | D4：boxed `L − y′∂L/∂y′ = C`（金色） | 守恒量读数：0.222 恒定 |
| 15 | 01:07–01:12 | It is the bridge between the ODE and its solution. | 同 D4 + 旁注：A first integral: the second derivative is gone. | 平板线 + 光标 |
| 16 | 01:13–01:18 | For our functional, L = √(1+y′²) / √(2gy). | E1：APPLY IT | 相平面 (y, y′) 等值线出现 |
| 17 | 01:18–01:22 | Beltrami turns a second-order ODE into a first integral. | E2：`L − y′∂L/∂y′ = 1/(√(2gy)√(1+y′²)) = C` | 解轨迹在金色等值线上生长 |
| 18 | 01:23–01:26 | y (1 + y′²) = 2a — now it is separable. | E3：`y(1+y′²) = 2a`（金色） | 等值线 + 轨迹光点 |
| 19 | 01:28–01:31 | Substitute y = a(1 − cos θ). | F1：SUBSTITUTE | 滚轮开始滚动，摆线生长 |
| 20 | 01:32–01:35 | Then x = a(θ − sin θ). | F2：INTEGRATE dx/dθ = a(1−cos θ) | 摆线继续生长；珠子在轮缘 |
| 21 | 01:36–01:39 | A *cycloid* — the path traced by a rolling wheel. | F3：THE ANSWER `cycloid`（金色） | 摆线完成；A/B 标注 |
| 22 | 01:40–01:44 | The step textbooks skip. Now you can do it yourself. | —（板书淡出） | 结尾卡：BELTRAMI IDENTITY + `L − y′∂L/∂y′ = C` |

---

## 完整 8 分钟 EP.01 待补写的段落（v2 用）

以下为切片压缩掉、完整集要展开的部分。写法同上一张表：**字幕只写一句判断，公式写进板书；一个 beat 一个焦点。**

### A. 开场 / 历史（0:00–1:10，待写）

- 1696 年伯努利在《Acta Eruditorum》公开挑战："从 A 到 B，什么曲线最快？"
- 牛顿收到挑战后一夜解出，匿名发表；伯努利认出"从爪印认出狮子"。
- 只作为 30 秒蒙太奇；重点不是历史，而是"问题为什么难"。

### B. 变分法的完整推导（1:10–3:40，待写）

- 泛函的定义与"函数 → 数"的类比。
- 变分 δy 与边界条件 δy(A)=δy(B)=0。
- δT = 0 对任意 δy 成立 → 分部积分 → 边界项消失 → E-L 引理。
- 板书：每一步都保留，不跳。

### C. Beltrami 的语境（3:40–5:00）

- 为什么"不显含 x"⇒ 守恒量；与物理能量守恒的对应。
- 什么时候**不能**用（L 显含 x 的例子：受迫振动）。
- 记忆点：`L − y′L_y′ = const` 与 `H = y′L_y′ − L` 是同一个量的两种符号。

### D. 边界条件与数值（5:00–6:30）

- 端点方程：`y₁ = a(1−cosθ₁)`，`x₁ = a(θ₁−sinθ₁)`。
- 消去 a：`x₁/y₁ = (θ₁−sinθ₁)/(1−cosθ₁)` → 数值解 θ₁≈3.5084（端点 2,1）。
- 动画：读数器求解过程（迭代收敛）。

### E. 等时性与历史收尾（6:30–8:00）

- 摆线的等时性（tautochrone）：从任意点释放，到达最低点时间相同。
- 为什么同一个曲线同时是最速降线和等时线？—— 一句话点到为止，留给下一集。
- 收尾：公式卡 + 2 个自测题 + 下集预告。

---

## 写作规则（下一版沿用）

1. **一条字幕一个判断**，≤ 12 个英文词；不写"欢迎来到本集"这类废话。
2. **公式不朗读**；字幕只解释"为什么"，公式放在板书里由动画推进。
3. **术语第一次出现时给英文全称**（Euler–Lagrange、Beltrami identity、cycloid、tautochrone）。
4. **重要结论给足停留**（≥3s）；推导行可以快，结论行不能快。
5. **给非英语观众留余地**：句子主谓宾清晰，不用俚语；数学符号前后留空格（`L − y′∂L/∂y′ = C`）。
6. **强调词每句最多 1–2 个**，只给概念名词或关键数字（与 03 论文的"金色关键词"规则一致）。
