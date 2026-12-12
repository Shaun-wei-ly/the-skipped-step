# THE SKIPPED STEP · EP.01 字幕台本（EN / 中文双语）v2

> 由 `02-讲习引擎-试作/js/episode.js` 自动生成，勿手改。

- 总时长：**500.0 s**（8:20）
- 帧率：30 fps；总帧数 15000
- 形式：无旁白；双语字幕（英文主行 + 中文副行）+ 板书公式 + 模型台动画

## 章节结构

| # | 时间 | 章节 | 副题 | 场景 | 板书 |
|---|------|------|------|------|------|
| — | 0:00.00–0:18.00 | （标题/收尾） |  | title | — |
| I | 0:18.00–1:12.00 | The Challenge | NEWTON · BERNOULLI · 1696 | history | A |
| II | 1:12.00–2:22.00 | The Question | A FUNCTIONAL OF THE WHOLE CURVE | question | B |
| III | 2:22.00–4:12.00 | The Tool | CALCULUS OF VARIATIONS | variation | C |
| IV | 4:12.00–5:12.00 | The Skipped Step | BELTRAMI IDENTITY | invariant | D |
| V | 5:12.00–6:02.00 | The Same Trick | A MINIMAL SURFACE | catenoid | X |
| VI | 6:02.00–6:44.00 | The Reduction | ODE → FIRST INTEGRAL | contour | E |
| VII | 6:44.00–7:32.00 | The Answer | THE CYCLOID | solve | F |
| VIII | 7:32.00–8:04.00 | The Other Miracle | THE TAUTOCHRONE | tautochrone | G |
| — | 8:04.00–8:20.00 | （标题/收尾） |  | end | — |

## 双语字幕

| 时间 | 英文（主） | 中文（副） |
|------|------------|------------|
| 0:01.20–0:05.80 | A bead slides from A to B. Which path is fastest? | 珠子从 A 滑到 B。哪条路最快？ |
| 0:06.20–0:10.60 | Not the shortest. Not the straight one. | 不是最短的路，也不是直线。 |
| 0:11.00–0:16.20 | Bernoulli, 1696. A problem that took Europe a year. | 伯努利，1696。一道让欧洲花了一年才解开的题。 |
| 0:19.00–0:23.20 | June 1696. Acta Eruditorum. | 1696 年 6 月，《学术纪事》。 |
| 0:23.60–0:27.80 | Johann Bernoulli issues a public challenge. | 约翰·伯努利公开出题挑战。 |
| 0:28.20–0:32.40 | Find the curve of fastest descent. | 寻找下滑最快的曲线。 |
| 0:32.80–0:37.00 | Europe’s best mathematicians receive it. | 全欧洲最优秀的数学家门都收到了它。 |
| 0:37.40–0:41.60 | Months pass. No solution. | 几个月过去，无人给出解答。 |
| 0:42.00–0:46.20 | January 1697. The problem reaches Newton. | 1697 年 1 月，题目送到牛顿手上。 |
| 0:46.60–0:50.80 | He solves it in one night. | 他用一个晚上解了出来。 |
| 0:51.20–0:55.40 | Then publishes it anonymously. | 然后匿名发表。 |
| 0:55.80–1:00.00 | Bernoulli: “I know the lion by his claw.” | 伯努利：「我从爪痕认出了狮子。」 |
| 1:00.40–1:04.60 | The answer is a cycloid. | 答案是摆线。 |
| 1:05.00–1:09.20 | But how do you find it — without guessing? | 但怎么找到它，而不是靠猜？ |
| 1:09.60–1:11.80 | The general machine comes later. | 通用机器要到后来才出现。 |
| 1:13.00–1:17.20 | Forget history. Start with the physics. | 先放下历史，从物理开始。 |
| 1:17.60–1:21.80 | A bead slides without friction. Gravity does the work. | 珠子无摩擦下滑，重力做功。 |
| 1:22.20–1:26.40 | At height y, its speed is fixed by energy. | 在高度 y 处，速度由能量定死。 |
| 1:26.80–1:31.00 | v = √(2gy) | v = √(2gy) |
| 1:31.40–1:35.60 | The travel time is the integral of ds over v. | 总时间就是 ds/v 的积分。 |
| 1:36.00–1:40.20 | A little piece of arc: ds = √(1+y′²) dx. | 弧长微元：ds = √(1+y′²) dx。 |
| 1:40.60–1:44.80 | So the time is a functional of the whole curve. | 于是时间成为整条曲线的泛函。 |
| 1:45.20–1:49.40 | T[y] = ∫₀ˣ¹ √(1+y′²)/√(2gy) dx. | T[y] = ∫₀ˣ¹ √(1+y′²)/√(2gy) dx。 |
| 1:49.80–1:54.00 | A function takes a number to a number. | 函数把一个数变成一个数。 |
| 1:54.40–1:58.60 | A functional takes a curve to a number. | 泛函把一条曲线变成一个数。 |
| 1:59.00–2:03.20 | We want the curve with the smallest number. | 我们要让这个数最小的曲线。 |
| 2:03.60–2:07.80 | The straight line? No — shortest is not fastest. | 直线？不——最短不等于最快。 |
| 2:08.20–2:12.40 | Watch two beads race. | 看两颗珠子赛跑。 |
| 2:12.80–2:17.00 | Cycloid: 0.81 s. Straight line: 1.01 s. | 摆线 0.81 秒；直线 1.01 秒。 |
| 2:17.40–2:21.80 | Now: how do you find such a curve without guessing? | 那么，怎样不用猜就能找到它？ |
| 2:23.00–2:27.20 | Perturb the curve a little. | 把曲线轻轻扰动一下。 |
| 2:27.60–2:31.80 | y(x) → y(x) + ε η(x). | y(x) → y(x) + ε η(x)。 |
| 2:32.20–2:36.40 | η must vanish at both endpoints. | η 在两个端点处必须为零。 |
| 2:36.80–2:41.00 | At the minimum, this changes nothing — to first order. | 在极小处，一阶变化必须为零。 |
| 2:41.40–2:45.60 | δT = 0. | δT = 0。 |
| 2:46.00–2:50.20 | Expand: L depends on y and y′. | 展开：L 依赖于 y 与 y′。 |
| 2:50.60–2:54.80 | δT = ∫(∂L/∂y δy + ∂L/∂y′ δy′) dx. | δT = ∫(∂L/∂y δy + ∂L/∂y′ δy′) dx。 |
| 2:55.20–2:59.40 | The y′ term needs integration by parts. | 含 y′ 的项需要分部积分。 |
| 2:59.80–3:04.00 | ∫ ∂L/∂y′ δy′ dx = [∂L/∂y′ δy] − ∫ d/dx(∂L/∂y′) δy dx. | ∫ ∂L/∂y′ δy′ dx = [∂L/∂y′ δy] − ∫ d/dx(∂L/∂y′) δy dx。 |
| 3:04.40–3:08.60 | The boundary term vanishes: δy = 0 at both ends. | 边界项为零：两端 δy = 0。 |
| 3:09.00–3:13.20 | So δT = ∫ [∂L/∂y − d/dx ∂L/∂y′] δy dx. | 于是 δT = ∫ [∂L/∂y − d/dx ∂L/∂y′] δy dx。 |
| 3:13.60–3:17.80 | This must vanish for every admissible δy. | 这对任意允许的 δy 都必须为零。 |
| 3:18.20–3:22.40 | The only way: the bracket is zero. | 唯一的可能：方括号本身为零。 |
| 3:22.80–3:27.00 | That is the Euler–Lagrange equation. | 这就是欧拉–拉格朗日方程。 |
| 3:27.40–3:31.60 | d/dx(∂L/∂y′) − ∂L/∂y = 0. | d/dx(∂L/∂y′) − ∂L/∂y = 0。 |
| 3:32.00–3:36.20 | A second-order ODE — and here, nonlinear. | 一个二阶常微分方程——这里是非线性的。 |
| 3:36.60–3:40.80 | This is the machine behind all such problems. | 这就是解决所有这类问题的机器。 |
| 3:41.20–3:45.40 | Substitute our L, and it becomes a nonlinear mess. | 代入我们的 L，它立刻变得很难看。 |
| 3:45.80–3:50.00 | Direct solution? Possible, but painful. | 直接解？可以，但非常痛苦。 |
| 3:50.40–3:54.60 | There is a shortcut. | 有一条捷径。 |
| 3:55.00–3:59.20 | It uses a special feature of this L. | 它利用了 L 的一个特殊性质。 |
| 3:59.60–4:03.80 | The feature: L does not contain x explicitly. | 这个性质：L 不显含 x。 |
| 4:04.20–4:08.40 | That changes everything. | 这改变了一切。 |
| 4:08.60–4:11.80 | Here is how. | 下面来看。 |
| 4:13.00–4:17.20 | Start from Euler–Lagrange. | 从欧拉–拉格朗日方程出发。 |
| 4:17.60–4:21.80 | Look at the total derivative of L. | 看 L 的全导数。 |
| 4:22.20–4:26.40 | d/dx L = Lₓ + L_y y′ + L_p y″. | d/dx L = Lₓ + L_y y′ + L_p y″。 |
| 4:26.80–4:31.00 | And d/dx(L − y′L_p) = Lₓ + y′(L_y − d/dx L_p). | 而 d/dx(L − y′L_p) = Lₓ + y′(L_y − d/dx L_p)。 |
| 4:31.40–4:35.60 | Under Euler–Lagrange, the bracket vanishes. | 在欧拉–拉格朗日方程下，括号为零。 |
| 4:36.00–4:40.20 | So d/dx(L − y′L_p) = ∂L/∂x. | 所以 d/dx(L − y′L_p) = ∂L/∂x。 |
| 4:40.60–4:44.80 | If L has no explicit x, the right side is zero. | 若 L 不显含 x，右端为零。 |
| 4:45.20–4:49.40 | Then L − y′ ∂L/∂y′ is constant. | 那么 L − y′ ∂L/∂y′ 是常数。 |
| 4:49.80–4:54.00 | This is the Beltrami identity. | 这就是贝尔特拉米恒等式。 |
| 4:54.40–4:58.60 | A first integral — one derivative is gone. | 一个首次积分——少了一次导数。 |
| 4:59.00–5:03.20 | In physics: the energy-like conserved quantity. | 在物理里：类能量的守恒量。 |
| 5:03.60–5:07.80 | The step textbooks skip. | 教材跳过的那一步。 |
| 5:13.00–5:17.20 | The same trick solves a different problem. | 同一个技巧还能解另一个问题。 |
| 5:17.60–5:21.80 | A soap film between two rings: smallest area. | 两个圆环之间的皂膜：面积最小。 |
| 5:22.20–5:26.40 | Surface area: A = 2π ∫ r√(1+r′²) dx. | 表面积：A = 2π ∫ r√(1+r′²) dx。 |
| 5:26.80–5:31.00 | Again, F has no explicit x. | 同样，F 不显含 x。 |
| 5:31.40–5:35.60 | Beltrami: F − r′∂F/∂r′ = r/√(1+r′²) = C. | 贝尔特拉米：F − r′∂F/∂r′ = r/√(1+r′²) = C。 |
| 5:36.00–5:40.20 | So r/√(1+r′²) = C — a first-order ODE. | 于是 r/√(1+r′²) = C——一个一阶方程。 |
| 5:40.60–5:44.80 | Solve: r = C cosh((x − x₀)/C). | 解出：r = C cosh((x − x₀)/C)。 |
| 5:45.20–5:49.40 | A catenary. Rotate it: a catenoid. | 一条悬链线。旋转它：悬链面。 |
| 5:49.80–5:54.00 | Same Beltrami identity. Different solution. | 同一个贝尔特拉米恒等式，不同的解。 |
| 5:54.40–5:58.60 | That makes it a method, not a trick. | 这才让它成为方法，而不是技巧。 |
| 5:59.00–6:02.00 | Now back to the brachistochrone. | 现在回到最速降线。 |
| 6:03.00–6:07.20 | Apply Beltrami to our Lagrangian. | 把贝尔特拉米用到我们的拉格朗日量上。 |
| 6:07.60–6:11.80 | L = √(1+y′²)/√(2gy). | L = √(1+y′²)/√(2gy)。 |
| 6:12.20–6:16.40 | L − y′∂L/∂y′ = 1/(√(2gy)√(1+y′²)). | L − y′∂L/∂y′ = 1/(√(2gy)√(1+y′²))。 |
| 6:16.80–6:21.00 | Set it equal to C. | 令它等于 C。 |
| 6:21.40–6:25.60 | Multiply out: y(1+y′²) = 2a. | 化简：y(1+y′²) = 2a。 |
| 6:26.00–6:30.20 | Second order just became first order. | 二阶刚刚变成了一阶。 |
| 6:30.60–6:34.80 | The hard ODE is now separable. | 难解的方程现在可分离变量了。 |
| 6:35.20–6:39.40 | Next: solve it and see the curve. | 下一步：解出它，看看是什么曲线。 |
| 6:39.80–6:43.80 | The curve is waiting. | 曲线就在那里等着。 |
| 6:45.00–6:49.20 | Start from y(1+y′²) = 2a. | 从 y(1+y′²) = 2a 出发。 |
| 6:49.60–6:53.80 | Substitute y = a(1 − cos θ). | 令 y = a(1 − cos θ)。 |
| 6:54.20–6:58.40 | Then dx/dθ = a(1 − cos θ). | 于是 dx/dθ = a(1 − cos θ)。 |
| 6:58.80–7:03.00 | Integrate: x = a(θ − sin θ). | 积分：x = a(θ − sin θ)。 |
| 7:03.40–7:07.60 | A cycloid — a point on a rolling wheel. | 摆线——滚轮边缘上一点的轨迹。 |
| 7:08.00–7:12.20 | Now fix a and θ₁ by the endpoint. | 现在用端点定出 a 与 θ₁。 |
| 7:12.60–7:16.80 | y₁ = a(1 − cos θ₁), x₁ = a(θ₁ − sin θ₁). | y₁ = a(1 − cos θ₁)，x₁ = a(θ₁ − sin θ₁)。 |
| 7:17.20–7:21.40 | Eliminate a: x₁/y₁ = (θ₁ − sin θ₁)/(1 − cos θ₁). | 消去 a：x₁/y₁ = (θ₁ − sin θ₁)/(1 − cos θ₁)。 |
| 7:21.80–7:26.00 | For A=(0,0), B=(2,1): θ₁ = 3.5084, a = 0.5172. | 对 A=(0,0)、B=(2,1)：θ₁ = 3.5084，a = 0.5172。 |
| 7:26.40–7:31.80 | The fastest path is that cycloid. | 最快的路径就是这条摆线。 |
| 7:33.00–7:37.20 | The same curve holds a second secret. | 同一条曲线还藏着第二个秘密。 |
| 7:37.60–7:41.80 | Release a bead from anywhere on it. | 从它上面任意一点释放珠子。 |
| 7:42.20–7:46.40 | All beads reach the bottom at the same time. | 所有珠子会在同一时刻到达最低点。 |
| 7:46.80–7:51.00 | T = π√(a/g) — independent of the start. | T = π√(a/g)——与起点无关。 |
| 7:51.40–7:55.60 | Huygens used this for the pendulum clock. | 惠更斯把这条性质用在了摆钟上。 |
| 7:56.00–8:00.20 | One curve, two miracles. | 一条曲线，两个奇迹。 |
| 8:00.60–8:04.00 | And one identity that reveals both. | 而一个恒等式把它们都揭示出来。 |
| 8:05.00–8:09.20 | Euler–Lagrange. Beltrami. Cycloid. Tautochrone. | 欧拉–拉格朗日。贝尔特拉米。摆线。等时线。 |
| 8:09.60–8:14.00 | The steps textbooks skip — now you can derive them. | 教材跳过的步骤——现在你能自己推出来。 |
| 8:14.40–8:18.80 | Next: when a symmetry becomes a conservation law. | 下一集：当对称性变成守恒律。 |

## 板书内容（含出现时间）

### A · A HISTORY OF A PROBLEM

| 时间 | 标签 | 内容 |
|------|------|------|
| 0:19.50 | JUNE 1696 | Johann Bernoulli poses the problem |
| 0:27.50 | 1696 | Europe’s best mathematicians are challenged |
| 0:40.50 | JANUARY 1697 | Newton solves it in one night |
| 0:50.50 | ANONYMOUS | Bernoulli: “I know the lion by his claw.” |
| 0:59.50 | MAY 1697 | The answer: a cycloid |
| 1:06.00 | 1744 – 1755 | Euler and Lagrange build the general machine |
| 1:09.00 | 脚注 | *The problem came first. The method came later.* |

### B · THE FUNCTIONAL

| 时间 | 标签 | 内容 |
|------|------|------|
| 1:14.00 | TIME, NOT DISTANCE | `T[y] \;=\; \int \frac{ds}{v}` |
| 1:18.50 | SPEED FROM FALLING | `v = \sqrt{2gy}` |
| 1:24.50 | A NUMBER FOR EVERY CURVE | `T[y] \;=\; \int_{0}^{x_1} \frac{\sqrt{1+y'^{2}}}{\sqrt{2gy}}\,dx` |
| 1:40.50 | FUNCTION → FUNCTIONAL | `T: \{\text{curves}\} \;\longrightarrow\; \mathbb{R}` |
| 2:03.00 | 脚注 | *Minimize T over all admissible curves y(x).* |

### C · EULER–LAGRANGE

| 时间 | 标签 | 内容 |
|------|------|------|
| 2:24.00 | PERTURB THE PATH | `y(x) \;\longrightarrow\; y(x) + \varepsilon\,\eta(x)` |
| 2:28.50 | BOUNDARY CONDITIONS | `\eta(0)=\eta(x_1)=0` |
| 2:33.00 | FIRST VARIATION | `\delta T = \int \left( \frac{\partial L}{\partial y}\,\delta y + \frac{\partial L}{\partial y'}\,\delta y' \right) dx` |
| 2:51.00 | INTEGRATE BY PARTS | `\int \frac{\partial L}{\partial y'}\,\delta y'\,dx = \left[\frac{\partial L}{\partial y'}\delta y\right] - \int \frac{d}{dx}\frac{\partial L}{\partial y'}\,\delta y\,dx` |
| 3:05.00 | BOUNDARY TERM | `\left[\frac{\partial L}{\partial y'}\,\delta y\right]_{0}^{x_1} = 0` |
| 3:09.50 | WHAT REMAINS | `\delta T = \int \left( \frac{\partial L}{\partial y} - \frac{d}{dx}\frac{\partial L}{\partial y'} \right) \delta y\,dx` |
| 3:14.50 | FOR EVERY ADMISSIBLE δy | `\delta T = 0 \quad \text{for all } \delta y` |
| 3:19.00 | FUNDAMENTAL LEMMA | `\frac{\partial L}{\partial y} - \frac{d}{dx}\frac{\partial L}{\partial y'} = 0` |
| 3:23.50 | EULER–LAGRANGE | `\boxed{\;\frac{d}{dx}\frac{\partial L}{\partial y'} \;-\; \frac{\partial L}{\partial y} \;=\; 0\;}` |
| 3:33.00 | A SECOND-ORDER ODE | `\text{order } 2 \;-\; \text{nonlinear here}` |
| 3:44.00 | 脚注 | *Substitute L → a nonlinear ODE.* |

### D · THE SKIPPED STEP

| 时间 | 标签 | 内容 |
|------|------|------|
| 4:13.50 | FROM EULER–LAGRANGE | `\frac{\partial L}{\partial y} \;-\; \frac{d}{dx}\frac{\partial L}{\partial y'} \;=\; 0` |
| 4:18.00 | TOTAL DERIVATIVE | `\frac{d}{dx}\left( L - y'\frac{\partial L}{\partial y'} \right) \;=\; \frac{\partial L}{\partial x} + y'\left( \frac{\partial L}{\partial y} - \frac{d}{dx}\frac{\partial L}{\partial y'} \right)` |
| 4:37.00 | NO EXPLICIT x  ⇒  NO SOURCE | `L - y'\frac{\partial L}{\partial y'} \;=\; \text{const}` |
| 4:50.00 | BELTRAMI IDENTITY | `\boxed{\;L - y'\frac{\partial L}{\partial y'} \;=\; C\;}` |
| 4:59.00 | WHAT IT MEANS | First integral: one derivative removed |
| 5:04.00 | 脚注 | *In physics: the energy-like conserved quantity.* |

### X · TRANSFER: A MINIMAL SURFACE

| 时间 | 标签 | 内容 |
|------|------|------|
| 5:14.50 | SURFACE AREA | `A[r] = 2\pi \int r\sqrt{1+r'^{2}}\,dx` |
| 5:22.50 | SAME STRUCTURE | `F(r,r') = r\sqrt{1+r'^{2}}, \qquad \frac{\partial F}{\partial x} = 0` |
| 5:31.50 | BELTRAMI | `F - r'\frac{\partial F}{\partial r'} \;=\; \frac{r}{\sqrt{1+r'^{2}}} \;=\; C` |
| 5:37.20 | A FIRST-ORDER ODE | `\frac{r}{\sqrt{1+r'^{2}}} = C` |
| 5:41.20 | SOLVE | `r = C\cosh\!\left(\frac{x-x_0}{C}\right)` |
| 5:46.20 | ROTATE IT | A catenoid — the soap film |
| 5:55.00 | 脚注 | *Same step. Different L. That is transferability.* |

### E · APPLY

| 时间 | 标签 | 内容 |
|------|------|------|
| 6:04.00 | OUR LAGRANGIAN | `L \;=\; \frac{\sqrt{1+y'^{2}}}{\sqrt{2gy}}` |
| 6:12.50 | BELTRAMI | `L - y'\frac{\partial L}{\partial y'} \;=\; \frac{1}{\sqrt{2gy}\,\sqrt{1+y'^{2}}} \;=\; C` |
| 6:21.50 | A FIRST-ORDER ODE | `y\,\bigl(1+y'^{2}\bigr) \;=\; 2a` |
| 6:33.00 | 脚注 | *Second order → first order. That is the whole trick.* |

### F · SOLVE + BOUNDARY CONDITIONS

| 时间 | 标签 | 内容 |
|------|------|------|
| 6:45.50 | SUBSTITUTE | `y \;=\; a\,(1-\cos\theta)` |
| 6:54.50 | INTEGRATE  dx/dθ = a(1−cos θ) | `x \;=\; a\,(\theta - \sin\theta)` |
| 7:08.50 | ENDPOINT CONDITIONS | `y_1 = a(1-\cos\theta_1),\qquad x_1 = a(\theta_1-\sin\theta_1)` |
| 7:13.50 | ELIMINATE a | `\frac{x_1}{y_1} \;=\; \frac{\theta_1-\sin\theta_1}{1-\cos\theta_1}` |
| 7:21.50 | NUMERIC SOLUTION  (2, 1) | `\theta_1 = 3.5084,\qquad a = 0.5172` |
| 7:26.50 | THE ANSWER | `\text{cycloid}` |
| 7:29.00 | 脚注 | *T = 0.81 s, against 1.01 s for the straight line.* |

### G · THE SAME CURVE, A SECOND MIRACLE

| 时间 | 标签 | 内容 |
|------|------|------|
| 7:33.50 | TIME TO THE BOTTOM | `T \;=\; \pi\sqrt{\frac{a}{g}}` |
| 7:42.50 | INDEPENDENT OF THE START | `T(\theta_0) \;=\; \text{constant}` |
| 7:51.50 | HUYGENS, 1673 | the cycloidal pendulum clock |
| 8:00.00 | 脚注 | *One curve: brachistochrone and tautochrone.* |
