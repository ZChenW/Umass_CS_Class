# MATH 421 — 2026-09-24：$z^2$ 的像、有理函数与 $1/z$ 的球面几何

**日期：** 2026-09-24
**时长：** 约 75 分钟
**主题：** Images of grid lines under $z^2$；polynomials and rational functions；the reciprocal map $1/z$；extended complex plane；Riemann sphere and stereographic projection

---

## 资料与证据说明

本节笔记依据以下材料整理：

- **Echo360 Video 1：** 全程显示 `HDMI USB-C No Signal`，没有任何课堂画面内容。
- **Echo360 Video 2：** 教室黑板录像，是本节唯一包含课堂画面的来源。黑板公式、几何图形、announcements 均以该录像为准。
- **Audio track：** 音量很低，但归一化之后仍可使用。Whisper 自动转录存在 ASR 错误、符号丢失与噪声，因此只用于还原教师的讲解顺序、语气与强调，不用于核对公式。
- **Echo360 platform transcript：** 处理时平台上没有可用的独立 transcript。
- **上一节衔接：** 2026-09-22 的笔记结束于 $f(z)=z^2$ 对 vertical/horizontal lines 的像，并留下 $c=0$、$d=0$ 两个退化情形未处理。本节开头先补完这部分。

> **说明：** 本文中“课堂板书”指 Video 2 中可核对的黑板内容；“复习补充（课堂未展开）”是编者为了复习方便加入的标准数学补全，不属于课堂证据。

---

## 时间线

| 时间 | 内容 |
|---|---|
| 00:00–00:20 | 补完 $f(z)=z^2$：Cartesian grid lines 的像、$c=0$ 与 $d=0$ 退化情形、non-injectivity、交点计数、$f'(z)\ne0$ 处的保角性 |
| 00:20–00:31 | Polynomials 与 rational functions；rational function 的自然定义域；引入 $f(z)=1/z$ |
| 00:31–00:43 | $1/z$ 的 polar form；分解为 radial inversion $g$ 与 complex conjugation $h$；加入 point at infinity |
| 00:43–01:03 | Stereographic projection 与 Riemann sphere；南北半球、赤道、unit circle 的对应 |
| 01:03–01:13 | 证明 unit-circle inversion 对应赤道平面反射；complex conjugation 对应 $y=0$ 平面反射 |
| 01:13–01:15 | 开始一般事实：两个反射的复合是旋转；录像在应用到 $1/z$ 之前结束 |

---

## 公告

黑板上清楚写着：

- **HW2 due today 11:59 PM Gradescope.**

---

## 1. 补完 $f(z)=z^2$：Cartesian grid lines 的像

沿用上一节的记号：domain coordinate 为 $z=x+iy$，image coordinate 为 $w=u+iv$。映射为

$$
f(z)=z^2,\qquad u=x^2-y^2,\qquad v=2xy.
$$

### 1.1 Vertical line $L:x=c$

参数化 $z=c+it$，其中 $t\in\mathbb R$。则

$$
w=(c+it)^2=c^2-t^2+i(2ct).
$$

因此

$$
u=c^2-t^2,\qquad v=2ct.
$$

当 $c\ne0$ 时，可以用 $v=2ct$ 消去 $t$：

$$
t=\frac{v}{2c},
\qquad
u=c^2-\frac{v^2}{4c^2}.
$$

整理成标准形式：

$$
v^2=-4c^2\bigl(u-c^2\bigr).
$$

这是顶点在 $(c^2,0)$、开口向左的 parabola。注意 $c$ 与 $-c$ 给出同一条 image parabola，因为 $c^2$ 与 $(-c)^2$ 相同。

### 1.2 Horizontal line $M:y=d$

参数化 $z=t+id$。则

$$
w=(t+id)^2=t^2-d^2+i(2td).
$$

因此

$$
u=t^2-d^2,\qquad v=2dt.
$$

当 $d\ne0$ 时，用 $t=\dfrac{v}{2d}$ 消去 $t$：

$$
u=\frac{v^2}{4d^2}-d^2,
$$

即

$$
v^2=4d^2\bigl(u+d^2\bigr).
$$

这是顶点在 $(-d^2,0)$、开口向右的 parabola。同样，$d$ 与 $-d$ 给出同一条 image parabola。

### 1.3 为什么必须单独处理 $c=0$ 与 $d=0$

上面的消参步骤都做了除法：$t=v/(2c)$ 与 $t=v/(2d)$。当 $c=0$ 或 $d=0$ 时，这两个除法不合法，因此必须单独讨论。

**$c=0$：** 此时 $L$ 是 imaginary axis，$z=it$，于是

$$
f(it)=(it)^2=-t^2.
$$

当 $t$ 取遍实数时，$-t^2$ 取遍所有非正实数。所以 image 是 nonpositive real axis：

$$
(-\infty,0].
$$

**$d=0$：** 此时 $M$ 是 real axis，$z=t$，于是

$$
f(t)=t^2.
$$

当 $t$ 取遍实数时，$t^2$ 取遍所有非负实数。所以 image 是 nonnegative real axis：

$$
[0,\infty).
$$

几何上，这两条退化像正是两族抛物线在 $c\to0$ 或 $d\to0$ 时的极限：红色抛物线族塌缩到负实轴，黄色抛物线族塌缩到正实轴。两者都在原点相接。

### 1.4 Non-injectivity 与交点计数

$f(z)=z^2$ 不是 injective。事实上

$$
f(z_1)=f(z_2)
\iff
z_1^2=z_2^2
\iff
z_2=\pm z_1.
$$

因此 $x=c$ 与 $x=-c$ 有相同的 image；$y=d$ 与 $y=-d$ 也有相同的 image。

这解释了交点计数的“加倍”现象。取一条 vertical line $L:x=c$ 与一条 horizontal line $M:y=d$，它们在 domain 中只交于一点 $z=c+id$。但 image 曲线 $f(L)$ 与 $f(M)$ 却交于两点，因为这两条像曲线同时也是 $x=-c$ 与 $y=-d$ 的像。四个相关格点分成两对：

$$
\{c+id,-c-id\},
\qquad
\{c-id,-c+id\}.
$$

每一对中的两点互为相反数，所以分别映到同一点：

$$
f(c+id)=f(-c-id),
\qquad
f(c-id)=f(-c+id).
$$

这两组像通常不同，正好给出两条 image parabolas 的两个交点。

### 1.5 $f'(z)\ne0$ 处的保角性

课堂强调：complex differentiable function 在导数非零的点处保持曲线之间的夹角。对 $f(z)=z^2$，

$$
f'(z)=2z,
$$

所以唯一的 exceptional point 是 $z=0$。在 $z\ne0$ 处，vertical 与 horizontal grid lines 的像仍然正交；在 $z=0$ 处，两条坐标轴映到同一条实轴的两半，夹角从 $\pi/2$ 变成 $\pi$，即角度被“加倍”。

> **复习补充（课堂未展开）：** 更一般地，若 $f'(z_0)=0$ 且 $f$ 在 $z_0$ 附近有局部展开 $f(z)-f(z_0)\sim a_k(z-z_0)^k$，则夹角会被乘以 $k$。$z^2$ 在 $0$ 处对应 $k=2$，所以夹角加倍。

---

## 2. Polynomials 与 rational functions

### 2.1 Polynomials

Complex polynomial 定义为

$$
f:\mathbb C\to\mathbb C,
\qquad
f(z)=a_nz^n+a_{n-1}z^{n-1}+\cdots+a_1z+a_0,
$$

其中 $a_0,\dots,a_n\in\mathbb C$，$a_n\ne0$。称 $n$ 为 degree。

课堂强调 Fundamental Theorem of Algebra 的一个有用推论：**degree-$n$ polynomial equation 有 $n$ 个根，counting multiplicity。** 也就是说，给定 target value $\beta\in\mathbb C$，方程

$$
f(z)=\beta
$$

等价于

$$
a_nz^n+\cdots+(a_0-\beta)=0,
$$

这是 degree-$n$ 的 polynomial equation，因此有 $n$ 个根，counting multiplicity。

**必须注意措辞：** 这**不**意味着 $f$ 在每个 target 上都是字面意义的 $n$-to-1。例如 $f(z)=z^2$ 在 $\beta=0$ 处只有一个 preimage $z=0$，但这个根的重数是 $2$。所以正确的说法是“counting multiplicity 的 $n$ 个 preimages”，而不是“每个 target 都有 $n$ 个不同的 preimages”。

### 2.2 Rational functions

Rational function 定义为

$$
f(z)=\frac{p(z)}{q(z)},
$$

其中 $p,q$ 是 polynomials。它的自然定义域是

$$
\mathbb C\setminus\{z:q(z)=0\}.
$$

排除的点数至多为 $\deg q$，counting distinct points（不按 multiplicity 计）。因此 rational function 是

$$
f:\mathbb C\setminus\{\text{finitely many points}\}\to\mathbb C.
$$

课堂指出，rational functions 一般和 polynomials 一样复杂，本节只研究其中最简单的非多项式例子：

$$
f(z)=\frac1z.
$$

---

## 3. The reciprocal map $f(z)=1/z$

### 3.1 Polar form

定义

$$
f(z)=\frac1z,
\qquad
f:\mathbb C\setminus\{0\}\to\mathbb C\setminus\{0\}.
$$

写 $z=re^{i\theta}$，$r>0$，则

$$
\frac1z=\frac{1}{r}e^{-i\theta}.
$$

也就是说：

$$
r\mapsto\frac1r,
\qquad
\theta\mapsto-\theta.
$$

### 3.2 分解为两个几何操作

课堂把 $f$ 分解为

$$
f=g\circ h=h\circ g,
$$

其中

$$
h(z)=\overline z
$$

是 reflection in the real axis（complex conjugation），而

$$
g(z)=\frac{z}{|z|^2}
$$

是 inversion in the unit circle。在 polar coordinates 中：

- $g$：$r\mapsto 1/r$，$\theta$ 不变；
- $h$：$r$ 不变，$\theta\mapsto-\theta$。

两者复合，正好给出 $r\mapsto1/r$、$\theta\mapsto-\theta$。

### 3.3 Unit-circle inversion $g$ 的性质

黑板列出：

- $g$ fixes every point on the unit circle；
- $g$ exchanges the inside and outside of the unit circle；
- $g$ is its own inverse，即 $g\circ g=\mathrm{id}$；
- $g$ 在 ordinary complex plane 上于 $0$ 处未定义。

几何构造：给定点 $P$，沿从原点出发的同一条 ray，把距离 $r$ 换成 $1/r$。若 $P$ 在 unit circle 外，$g(P)$ 在 unit circle 内；反之亦然。unit circle 上的点不动。这就是“reflection in the circle”的直观含义。

### 3.4 加入 point at infinity

由于 $r\to\infty$ 时 $1/r\to0$，$r\to0$ 时 $1/r\to\infty$，自然地把 $0$ 与 $\infty$ 配对。于是 adjoin a point $\infty$，定义 extended complex plane

$$
\widehat{\mathbb C}=\mathbb C\cup\{\infty\},
$$

并扩展 $g$：

$$
g(0)=\infty,
\qquad
g(\infty)=0.
$$

这样 $g$ 成为 $\widehat{\mathbb C}$ 上的 bijection，并且仍然满足 $g\circ g=\mathrm{id}$。

---

## 4. Stereographic projection 与 Riemann sphere

### 4.1 Unit sphere 与 north pole

取 unit sphere

$$
S^2=\{(x,y,z)\in\mathbb R^3:x^2+y^2+z^2=1\},
$$

north pole 为

$$
N=(0,0,1).
$$

把 equatorial plane $z=0$ 与 $\mathbb R^2\cong\mathbb C$ 等同起来。

### 4.2 投影的定义

Stereographic projection 把 $P\in S^2\setminus\{N\}$ 映到直线 $NP$ 与平面 $z=0$ 的交点：

$$
F:S^2\setminus\{N\}\to\mathbb R^2\cong\mathbb C.
$$

当 $P$ 趋近 $N$ 时，直线 $NP$ 趋于水平，交点趋于无穷，因此 $|F(P)|\to\infty$。于是扩展为

$$
\overline F:S^2\to\widehat{\mathbb C},
\qquad
\overline F(N)=\infty.
$$

这是一个 bijection。

### 4.3 几何对应

黑板记录：

- equator 映到 unit circle；
- northern hemisphere（$z>0$）映到 unit circle 外部；
- southern hemisphere（$z<0$）映到 unit circle 内部；
- north pole 对应 $\infty$。

直观上，$P$ 越靠近 north pole，$F(P)$ 离原点越远；$P$ 越靠近 south pole，$F(P)$ 越靠近原点。

> **说明：** 黑板上没有显式推导 stereographic projection 的坐标公式。因此本文不把坐标公式当作课堂推导内容；如需使用，应作为标准补充自行验证。

---

## 5. $1/z$ 的球面几何

### 5.1 $g$ 对应赤道平面反射

课堂用 Euclidean geometry 证明：unit-circle inversion $g$ 在 Riemann sphere 上对应 reflection in the equatorial plane $z=0$。

证明思路（课堂展开）：

1. 取 vertical slice，包含 north pole $N$、origin $O$、以及球面上的点 $P$。
2. 设 $q=F(P)$ 是 $P$ 的 stereographic image，$r(P)$ 是 $P$ 关于 $z=0$ 的反射点，$t=F(r(P))$。
3. 要证 $t$ 与 $q$ 满足 unit-circle inversion 关系，即 $t$ 与 $q$ 在同一条 ray 上，且 $|Ot|\cdot|Oq|=1$。
4. 利用圆周角定理与相似三角形：$\triangle NOQ\sim\triangle NOT$（在适当的顶点对应下），从而得到

$$
\frac{|OQ|}{|ON|}=\frac{|ON|}{|OT|}.
$$

由于 $|ON|=1$（unit sphere 半径），得到

$$
|OQ|\cdot|OT|=1.
$$

这正是 unit-circle inversion。因此 $g$ 对应赤道平面反射。

### 5.2 $h$ 对应 $y=0$ 平面反射

Complex conjugation $h(z)=\overline z$ 是 reflection in the real axis（即平面中的直线 $y=0$）。在 $\mathbb R^3$ 中，这条直线对应平面 $y=0$。把球面上的点关于平面 $y=0$ 反射，再投影回平面，正好给出 complex conjugation。因此：

- $g$ $\longleftrightarrow$ reflection in $z=0$；
- $h$ $\longleftrightarrow$ reflection in $y=0$。

### 5.3 两个反射的复合

课堂最后开始一般事实：**两个反射的复合是旋转。** 若两条直线（或两个平面）交于角 $\theta$，则复合是旋转 $2\theta$。

课堂用平面情形说明：设 $R_1,R_2$ 分别是关于直线 $L_1,L_2$ 的反射，$L_1$ 与 $L_2$ 夹角为 $\theta$。取点 $Q$，则 $R_2R_1(Q)$ 与 $Q$ 到交点等距，且旋转角为 $2\theta$。证明用两个 isosceles triangles 与角度相加即可。

**录像在此处结束**，教师尚未把该结论显式应用到 $1/z$。

> **复习补充（课堂未展开）：** 在 Riemann sphere 上，平面 $z=0$ 与平面 $y=0$ 沿 $x$-axis 正交相交，夹角为 $\pi/2$。因此它们的复合是旋转 $2\cdot(\pi/2)=\pi$，即绕 $x$-axis 的 $\pi$-rotation。于是

$$
f(z)=\frac1z=g\circ h=h\circ g
$$

在 Riemann sphere 上对应绕 $x$-axis 的 $\pi$-rotation。这个 $\pi$-rotation 交换 north pole 与 south pole，对应 $\infty\leftrightarrow0$；它保持 equator 不变，对应 unit circle 不动；它交换 northern 与 southern hemispheres，对应 unit circle 内外互换。这与 $1/z$ 的解析性质完全一致。

---

## 6. 常见错误

1. **把 $c=0$ 或 $d=0$ 直接代入消参公式。**  
   消参时除以 $2c$ 或 $2d$，$c=0$ 或 $d=0$ 时必须单独处理，否则会得到无意义的表达式。

2. **把 $z^2$ 说成“每个 target 都有两个不同 preimages”。**  
   正确说法是 counting multiplicity 的两个 preimages。$z=0$ 处只有一个 distinct preimage，但重数为 $2$。

3. **把 degree-$n$ polynomial 说成字面 $n$-to-1。**  
   只有在 counting multiplicity 的意义下才是 $n$ 个根。distinct preimages 的数目可能更少。

4. **混淆 $g$ 与 $h$ 的几何作用。**  
   $g(z)=z/|z|^2$ 是 unit-circle inversion，$r\mapsto1/r$，$\theta$ 不变；$h(z)=\overline z$ 是 real-axis reflection，$r$ 不变，$\theta\mapsto-\theta$。

5. **忘记 $g$ 在 $0$ 处未定义。**  
   在 ordinary complex plane 上 $g(0)$ 无定义；只有 adjoin $\infty$ 之后才有 $g(0)=\infty$、$g(\infty)=0$。

6. **把 stereographic projection 的 north pole 与 south pole 对应搞反。**  
   north pole 对应 $\infty$；northern hemisphere 对应 unit circle 外部；southern hemisphere 对应 unit circle 内部。

7. **把 $g$ 的球面对应说成“关于球心的反射”。**  
   不是关于球心的点反射，而是关于 equatorial plane $z=0$ 的平面反射。

8. **把 $h$ 的球面对应说成“关于 $x$-axis 的旋转”。**  
   $h$ 对应关于平面 $y=0$ 的反射，不是旋转。

9. **把录像结尾的 $\pi$-rotation 结论当作课堂已明确说出的内容。**  
   录像在一般 composition-of-reflections 论证中结束，教师尚未显式应用到 $1/z$。本文已将该结论标为复习补充。

---

## 7. 复习清单

- [ ] 能写出 $f(z)=z^2$ 对 vertical line $x=c$ 的像：
  $$v^2=-4c^2(u-c^2),$$
  并说明 $c=0$ 时像为 $(-\infty,0]$。
- [ ] 能写出 $f(z)=z^2$ 对 horizontal line $y=d$ 的像：
  $$v^2=4d^2(u+d^2),$$
  并说明 $d=0$ 时像为 $[0,\infty)$。
- [ ] 能解释为什么 $c=0$ 与 $d=0$ 必须单独处理（消参时除以 $2c$、$2d$）。
- [ ] 能说明 $f(z)=z^2$ 的 non-injectivity：$f(z_1)=f(z_2)\iff z_2=\pm z_1$。
- [ ] 能解释 domain 中一个交点为何在 image 中变成两个交点。
- [ ] 能陈述 $f'(z)\ne0$ 处保角性，并指出 $z^2$ 的 exceptional point 是 $z=0$。
- [ ] 能写出 complex polynomial 的一般形式与 degree 定义。
- [ ] 能陈述 Fundamental Theorem of Algebra：degree-$n$ polynomial equation 有 $n$ 个根，counting multiplicity；并避免字面 $n$-to-1 的错误说法。
- [ ] 能写出 rational function 的形式与自然定义域。
- [ ] 能写出 $1/z$ 的 polar form：$r\mapsto1/r$，$\theta\mapsto-\theta$。
- [ ] 能写出 $1/z=g\circ h=h\circ g$，其中 $g(z)=z/|z|^2$，$h(z)=\overline z$。
- [ ] 能列出 $g$ 的四条性质：fix unit circle、exchange inside/outside、self-inverse、在 $0$ 处未定义。
- [ ] 能说明为何要 adjoin $\infty$，并写出 $g(0)=\infty$、$g(\infty)=0$。
- [ ] 能写出 extended complex plane $\widehat{\mathbb C}=\mathbb C\cup\{\infty\}$。
- [ ] 能描述 stereographic projection 的构造与 $S^2\to\widehat{\mathbb C}$ 的 bijection。
- [ ] 能写出四条几何对应：equator $\leftrightarrow$ unit circle；northern hemisphere $\leftrightarrow$ exterior；southern hemisphere $\leftrightarrow$ interior；north pole $\leftrightarrow\infty$。
- [ ] 能说明 $g$ 对应赤道平面 $z=0$ 反射，$h$ 对应平面 $y=0$ 反射。
- [ ] 能陈述“两个反射的复合是旋转 $2\theta$”。
- [ ] **复习补充（课堂未展开）：** 能说明 $z=0$ 与 $y=0$ 正交，因此 $1/z$ 在 Riemann sphere 上对应绕 $x$-axis 的 $\pi$-rotation。

---

## 8. 小结

本节从上一节留下的 $f(z)=z^2$ 出发，补完了 Cartesian grid lines 的像：vertical lines 映为开口向左的抛物线，horizontal lines 映为开口向右的抛物线，$c=0$ 与 $d=0$ 分别给出负实轴与正实轴。$z^2$ 的 non-injectivity 解释了 image 中交点计数的加倍现象；$f'(z)=2z$ 在 $z=0$ 处为零，正是保角性失效的唯一位置。

随后引入 polynomials 与 rational functions，并强调 Fundamental Theorem of Algebra 的正确表述是 counting multiplicity 的 $n$ 个根，而非字面的 $n$-to-1。

本节的主体是 $f(z)=1/z$。在 polar coordinates 下它是 $r\mapsto1/r$、$\theta\mapsto-\theta$，可分解为 unit-circle inversion $g$ 与 complex conjugation $h$ 的复合。为了让它成为 bijection，adjoin point at infinity，得到 extended complex plane $\widehat{\mathbb C}$。通过 stereographic projection，$\widehat{\mathbb C}$ 与 Riemann sphere $S^2$ 一一对应：equator 对应 unit circle，northern hemisphere 对应外部，southern hemisphere 对应内部，north pole 对应 $\infty$。

最后，课堂证明 $g$ 对应赤道平面反射、$h$ 对应平面 $y=0$ 反射，并开始一般事实：两个反射的复合是旋转。录像在应用到 $1/z$ 之前结束。作为复习补充，$z=0$ 与 $y=0$ 正交，因此 $1/z$ 在 Riemann sphere 上对应绕 $x$-axis 的 $\pi$-rotation——这正是 $1/z$ 交换 $0$ 与 $\infty$、保持 unit circle、交换内外部的球面几何解释。
