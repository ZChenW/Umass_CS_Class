# MATH 421 — 2026-09-17：复函数、反函数、复对数与主值平方根

## 资料与证据说明

- 本节内容依据课堂自动语音转录与人工核对的 Video 2 黑板记录整理。
- Video 1 全程为 HDMI/USB-C 无信号，因此本节笔记不引用 Video 1 的画面内容。
- 自动转录没有可靠时间戳，本笔记不提供伪时间戳。
- 当转录与黑板核对冲突时，以 Video 2 黑板核对中的公式、端点开闭、domain/codomain/range 与章节结构为准。
- 以下每个主要部分均标注“来源：课堂转录；Video 2 黑板核对”。若为连贯性加入标准数学解释，会明确标为“补充说明”。

---

## 本节知识地图与学习目标

来源：课堂转录；Video 2 黑板核对。

本节从复函数的基本表示出发，讨论：

1. 复函数的 Cartesian 与 polar 表示；
2. $z^n$ 与 $e^z$ 的几何作用；
3. injective、surjective、bijective、range、inverse 的定义；
4. 通过限制 domain、把 codomain 改为 range 来构造反函数；
5. 实函数 $\sin$ 与 $\arcsin$ 作为暖身例子；
6. 指数函数限制到 strip 后构造 principal logarithm；
7. principal $\operatorname{Log}$ 在负实轴的不连续性与 branch cut；
8. 指数方程 $e^z=\alpha$ 的全部解；
9. 平方映射限制到右半平面加正虚轴后构造 principal square root。

学习目标：

- 能写出复函数的 Cartesian 分解 $f(x+iy)=u(x,y)+iv(x,y)$；
- 能用 polar 表示解释 $z^n$ 与 $e^z$ 的几何作用；
- 能判断具体函数的 injective、surjective、bijective；
- 能说明 inverse 必须与具体 domain/codomain 配套；
- 能正确写出 principal $\operatorname{Log}$ 与 principal square root 的定义域、值域和端点约定；
- 能避免把 principal value 误认为多值逆关系只有一个值。

---

## 复函数的 Cartesian/polar 表示

来源：课堂转录；Video 2 黑板核对。

设
$$
f:D\to\mathbb C,\qquad D\subseteq\mathbb C.
$$
写
$$
z=x+iy,\qquad w=f(z)=u+iv.
$$
则复函数可以写成
$$
f(x+iy)=u(x,y)+iv(x,y).
$$
这里 $u,v$ 是实值函数。

例：
$$
f(z)=z^2.
$$
则
$$
f(x+iy)=(x+iy)^2=(x^2-y^2)+i(2xy),
$$
所以
$$
u=x^2-y^2,\qquad v=2xy.
$$

对
$$
w=z^n=(x+iy)^n,
$$
使用 binomial theorem，将偶数次 $iy$ 项归入实部，奇数次归入虚部。

黑板以 $n=3$ 为例：
$$
(x+iy)^3=(x^3-3xy^2)+i(3x^2y-y^3).
$$
因此
$$
u=x^3-3xy^2,\qquad v=3x^2y-y^3.
$$

polar 表示：若
$$
z=re^{i\theta},\qquad w=se^{i\phi},
$$
且
$$
w=z^2,
$$
则
$$
s=r^2,\qquad \phi\equiv 2\theta\pmod{2\pi}.
$$
几何意义是：模平方，辐角加倍。

补充说明：对一般 $n$ 次幂，若 $w=z^n$，则
$$
s=r^n,\qquad \phi\equiv n\theta\pmod{2\pi}.
$$
这解释了为什么 polar 表示通常比 Cartesian 展开更适合研究 $z^n$。

---

## $z^n$ 和 $e^z$ 的几何作用

来源：课堂转录；Video 2 黑板核对。

### $z^n$ 的几何作用

对
$$
z=re^{i\theta},\qquad w=z^n=se^{i\phi},
$$
有
$$
s=r^n,\qquad \phi\equiv n\theta\pmod{2\pi}.
$$
因此 $z\mapsto z^n$ 的作用是：

- 把模 $r$ 变为 $r^n$；
- 把辐角 $\theta$ 变为 $n\theta$，再模 $2\pi$。

### $e^z$ 的几何作用

课堂写出
$$
e^z=\sum_{n=0}^{\infty}\frac{z^n}{n!},
$$
并回顾其导数仍为 $e^z$。

若
$$
z=x+iy,
$$
则
$$
e^z=e^x e^{iy}.
$$
因此
$$
|e^z|=e^x>0,
$$
且 argument 为
$$
y\pmod{2\pi}.
$$

在 $z$ 平面中：

- 竖直线 $x=\text{constant}$ 在 $w=e^z$ 下变成以原点为圆心的圆；
- 水平线 $y=\text{constant}$ 在 $w=e^z$ 下变成从原点出发的射线。

也就是说，$z$ 平面的 grid 在指数映射下变成 $w$ 平面中的同心圆与射线。原点不在 image 中，因为
$$
|e^z|=e^x>0.
$$

---

## injective、surjective、bijective、range、inverse

来源：课堂转录；Video 2 黑板核对。

对函数
$$
f:A\to B.
$$

### injective

injective / one-to-one：
$$
a_1\ne a_2\Rightarrow f(a_1)\ne f(a_2).
$$
等价地，
$$
f(a_1)=f(a_2)\Rightarrow a_1=a_2.
$$

### surjective

surjective / onto：对每个 $b\in B$，至少有一个 $a\in A$ 满足
$$
f(a)=b.
$$

### bijective

bijective：同时 injective 和 surjective。等价地，每个 $b\in B$ 恰有一个原像。

### range

range 是
$$
\operatorname{range}(f)=\{f(a):a\in A\}.
$$
它是 codomain $B$ 的子集，可能等于 $B$，也可能不等于 $B$。

### inverse

$f$ 有反函数
$$
f^{-1}:B\to A
$$
当且仅当 $f$ 是 bijection。

通用方法：

- 限制 domain 以得到 injectivity；
- 把 codomain 改为实际 range 以得到 surjectivity。

补充说明：同一个公式在不同 domain/codomain 下可能具有不同的 injectivity、surjectivity 与 inverse。因此讨论 inverse 时必须同时说明 domain 与 codomain。

---

## $z^2$ 与 $e^z$ 的单射/满射判断

来源：课堂转录；Video 2 黑板核对。

### $f:\mathbb C\to\mathbb C$，$f(z)=z^2$

不是 injective，因为
$$
f(z)=f(-z).
$$
是 surjective，因为每个复数都有平方根。

### $f:\mathbb C\to\mathbb C$，$f(z)=e^z$

不是 injective，因为
$$
e^{z+2\pi i k}=e^z,\qquad k\in\mathbb Z.
$$
也不是 surjective 到整个 $\mathbb C$，因为
$$
e^z\ne 0.
$$
其 range 是
$$
\mathbb C\setminus\{0\}.
$$

更精确地，
$$
e^{z_1}=e^{z_2}\iff z_2=z_1+2\pi i k,\qquad k\in\mathbb Z.
$$

---

## 限制 domain、把 codomain 改为 range 的通用方法；实函数 $\sin$ / $\arcsin$ 暖身

来源：课堂转录；Video 2 黑板核对。

实函数
$$
\sin:\mathbb R\to\mathbb R
$$
既不 injective，也不 surjective。

限制为
$$
\sin:[-\pi/2,\pi/2]\to[-1,1]
$$
后成为 bijection，其反函数是
$$
\arcsin:[-1,1]\to[-\pi/2,\pi/2].
$$

这个例子说明：

- 先限制 domain，使函数 injective；
- 再把 codomain 改为实际 range，使函数 surjective；
- 最后得到 bijection，从而可以定义 inverse。

补充说明：$\sin^{-1}$ 通常表示 $\arcsin$，而 $\sin^2 x$ 表示 $(\sin x)^2$。这是记号惯例，不是函数幂。

---

## 将指数函数限制在 $-\pi<\operatorname{Im}z\le\pi$ 后构造 principal $\operatorname{Log}$

来源：课堂转录；Video 2 黑板核对。

将 $e^z$ 的 domain 限制到水平 strip
$$
S=\{x+iy:x\in\mathbb R,\ -\pi<y\le\pi\},
$$
并把 codomain 限制到
$$
\mathbb C\setminus\{0\},
$$
得到 bijection
$$
\exp:S\to\mathbb C\setminus\{0\}.
$$

对
$$
w=se^{i\phi},\qquad s>0,\qquad -\pi<\phi\le\pi,
$$
其反函数 principal complex logarithm 为
$$
\operatorname{Log}w=\log s+i\phi.
$$
这里小写 $\log s$ 是正实数上的普通自然对数；大写 $\operatorname{Log}$ 表示复对数的 principal value。

注意端点：

- strip 中 $y$ 的范围是
$$
-\pi<y\le\pi.
$$
- 角度范围是
$$
-\pi<\phi\le\pi.
$$
只保留一个周期边界，避免同时保留 $\phi=-\pi$ 与 $\phi=\pi$。

---

## principal Log 在负实轴的跳跃、branch cut $(-\infty,0]$、课堂只预告 complex differentiability

来源：课堂转录；Video 2 黑板核对。

警告：采用
$$
-\pi<\operatorname{Arg}z\le\pi
$$
时，principal $\operatorname{Log}$ 在负实轴处不连续。

原因是：当点从负实轴上方与下方接近时，角度分别接近 $\pi$ 与 $-\pi$，因此 $\operatorname{Log}$ 的虚部会从 $\pi$ 跳到 $-\pi$。

为了得到连续的 logarithm branch，去掉 nonpositive real axis，取
$$
\mathbb C\setminus(-\infty,0],
$$
并令
$$
-\pi<\operatorname{Arg}z<\pi.
$$
这样得到的 branch 在
$$
\mathbb C\setminus(-\infty,0]
$$
上连续。

课堂预告：这个连续 branch 之后会被证明为 complex differentiable，但本节没有推导导数公式。

补充说明：principal value 是人为选择的单值代表，不表示原来的多值逆关系只有一个值。此时只是在 $\mathbb C\setminus\{0\}$ 上作了单值选择；切去 $(-\infty,0]$ 后，才得到这里所说的连续 logarithm branch。

---

## $e^z=\alpha$ 的全部解

来源：课堂转录；Video 2 黑板核对。

对任意
$$
\alpha\ne 0,
$$
指数方程的全部解为
$$
e^z=\alpha\iff z=\operatorname{Log}\alpha+2\pi i k,\qquad k\in\mathbb Z.
$$

这与实函数中解三角方程时需要加入周期性类似。

补充说明：若使用其他 logarithm branch，则常数项会相应改变，但解集仍然相差 $2\pi i k$。

---

## 将平方映射限制到右半平面加正虚轴后构造 principal square root，并单独处理 $w=0$

来源：课堂转录；Video 2 黑板核对。

对
$$
f(z)=z^2,
$$
有
$$
f(z_1)=f(z_2)\iff z_2=\pm z_1.
$$
因此需从每一对 $\{z,-z\}$ 中恰选一个代表。

黑板采用半平面
$$
H=\{x+iy:x>0\}\cup\{iy:y\ge 0\}.
$$
等价地对非零点取角度范围
$$
-\frac{\pi}{2}<\theta\le\frac{\pi}{2}.
$$

限制后的平方映射
$$
z\mapsto z^2:H\to\mathbb C
$$
是 bijection。

若 $w\ne0$，写成
$$
w=se^{i\phi},\qquad s>0,\qquad -\pi<\phi\le\pi,
$$
其反函数 principal square root 为
$$
\sqrt{w}=\sqrt{s}\,e^{i\phi/2},
$$
值落在 $H$ 中。

单独定义 $w=0$ 的情形：
$$
\sqrt{0}=0.
$$
$0$ 属于 $H$，因为定义中保留了 $\{iy:y\ge0\}$ 这条非负虚轴射线。

端点检查：

- $H$ 的角度范围是
$$
-\frac{\pi}{2}<\theta\le\frac{\pi}{2}.
$$
- principal square root 的值落在 $H$ 中。
- 负实轴上的 principal square root 取正虚部。

补充说明：principal square root 与 $z^2$ 的 domain 限制必须配套。若换一个 domain 限制，则得到不同的 square root branch。

---

## 常见错误

来源：课堂转录；Video 2 黑板核对；补充说明。

1. 把 principal value 误认为多值逆关系只有一个值。
2. 声称 principal $\operatorname{Log}$ 在负实轴连续。
3. 忘记 inverse 必须与具体 domain/codomain 配套。
4. 在半开角度区间中同时保留两个周期边界，例如同时保留 $\phi=-\pi$ 与 $\phi=\pi$。
5. 把 $e^z$ 的 range 误写成整个 $\mathbb C$，忘记 $e^z\ne 0$。
6. 把 $H$ 误当成 principal square root 的 domain；$H$ 是平方映射的受限 domain，也是 principal square root 的 codomain/range。
7. 把 $\sin^{-1}$ 与 $\sin^2$ 的记号混淆。

---

## 考试检查清单

来源：课堂转录；Video 2 黑板核对；补充说明。

- 是否写清了 domain 与 codomain？
- 是否检查了 injective、surjective、bijective？
- 是否把 codomain 改为实际 range？
- 是否检查了角度区间的端点开闭？
- 是否只保留一个周期边界？
- 是否区分了 principal value 与多值逆关系？
- 是否区分了连续 logarithm branch 与 principal $\operatorname{Log}$？
- 是否单独处理了 $w=0$？
- 是否把 inverse 与具体 domain/codomain 配套？

---

## 自测题与简洁答案

来源：课堂转录；Video 2 黑板核对；补充说明。

### 1. 写出 $f(z)=z^3$ 的 Cartesian 分解。

答案：
$$
f(x+iy)=(x^3-3xy^2)+i(3x^2y-y^3).
$$
所以
$$
u=x^3-3xy^2,\qquad v=3x^2y-y^3.
$$

### 2. 判断 $f:\mathbb C\to\mathbb C$，$f(z)=z^2$ 是否 injective、surjective。

答案：不是 injective，因为 $f(z)=f(-z)$。是 surjective，因为每个复数都有平方根。

### 3. 判断 $f:\mathbb C\to\mathbb C$，$f(z)=e^z$ 是否 injective、surjective。

答案：不是 injective，因为
$$
e^{z+2\pi i k}=e^z.
$$
不是 surjective 到整个 $\mathbb C$，因为 $e^z\ne 0$。其 range 是 $\mathbb C\setminus\{0\}$。

### 4. 写出 principal $\operatorname{Log}$ 的定义域、值域与角度范围。

答案：定义域为
$$
\mathbb C\setminus\{0\},
$$
值域为
$$
\{x+iy:x\in\mathbb R,\ -\pi<y\le\pi\}.
$$
角度范围为
$$
-\pi<\phi\le\pi.
$$

### 5. 解方程 $e^z=1+i$。

答案：
$$
1+i=\sqrt{2}e^{i\pi/4}.
$$
所以
$$
z=\operatorname{Log}(1+i)+2\pi i k
=\log\sqrt{2}+i\frac{\pi}{4}+2\pi i k,\qquad k\in\mathbb Z.
$$

### 6. 写出构造 principal square root 时平方映射的 domain 限制，并给出反函数的 domain、codomain 与公式。

答案：把平方映射的 domain 限制为
$$
H=\{x+iy:x>0\}\cup\{iy:y\ge 0\},
$$
等价角度范围为
$$
-\frac{\pi}{2}<\theta\le\frac{\pi}{2}.
$$
于是
$$
z\mapsto z^2:H\to\mathbb C
$$
是 bijection，其反函数为
$$
\sqrt{\cdot}:\mathbb C\to H.
$$
若 $w\ne0$，写成
$$
w=se^{i\phi},\qquad s>0,\qquad -\pi<\phi\le\pi,
$$
则
$$
\sqrt{w}=\sqrt{s}\,e^{i\phi/2}.
$$
$w=0$ 时，$\sqrt{0}=0$。
