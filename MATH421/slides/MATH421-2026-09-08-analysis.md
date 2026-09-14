# MATH 421 — 2026-09-08 第一讲：课程概览与复数几何

> 资料来源：课堂录音转录与 Video 2 黑板画面。转录没有可靠时间戳；行政信息以可辨认的黑板内容为准。

---

## 本节知识地图

- **课程行政信息**：考试安排、成绩构成、教材、课程节奏。
- **复数是什么**：复数作为有序实数对 $a+bi$，核心关系 $i^2=-1$。
- **复数算术**：
  - 加法：实部、虚部分别相加；
  - 乘法：展开并使用 $i^2=-1$；
  - 除法：乘以共轭，把分母化为实数；
  - 复数构成一个域。
- **复数出现的历史动机**：
  - 二次方程求根时遇到负数开方；
  - 配方法与二次公式；
  - 判别式与抛物线无实根；
  - 代数基本定理：$n$ 次多项式在复数中有 $n$ 个根，计重数。
- **复数与线性代数**：
  - 实矩阵未必能实对角化；
  - 在复数上更容易对角化；
  - 特征值是特征方程 $\det(A-\lambda I)=0$ 的根；
  - 旋转矩阵例子：非平凡旋转无实特征向量，但有复特征值。
- **复数的几何**：
  - 复数对应平面点/向量；
  - 加法是向量加法；
  - 极坐标下乘法：长度相乘，角度相加；
  - 乘以固定复数 $\alpha=re^{i\theta}$ 等价于缩放 $r$ 并逆时针旋转 $\theta$。
- **复函数初步**：
  - 复函数 $f:\mathbb C\to\mathbb C$ 的“图像”在四维中，不能像实函数那样画图；
  - 例子：$z\mapsto z^2$，长度平方、角度加倍；
  - 区域例子：右半平面在 $z^2$ 下的像；
  - 复指数函数：用幂级数定义 $e^z=\sum_{n=0}^\infty z^n/n!$；
  - 预告：指数函数与三角函数在复数中会出现深刻联系。

---

## 核心公式

### 复数基本形式

$$
z=a+bi,\qquad a,b\in\mathbb R,\qquad i^2=-1.
$$

### 加法

$$
(a+bi)+(c+di)=(a+c)+(b+d)i.
$$

### 乘法

$$
(a+bi)(c+di)=ac+adi+bci+bdi^2
=(ac-bd)+(ad+bc)i.
$$

### 共轭

$$
\overline{a+bi}=a-bi.
$$

### 除法

$$
\frac1{a+bi}=\frac{a-bi}{(a+bi)(a-bi)}
=\frac{a-bi}{a^2+b^2}
=\frac{a}{a^2+b^2}-\frac{b}{a^2+b^2}i,
\qquad a+bi\ne 0.
$$

更一般地：

$$
\frac{c+di}{a+bi}
=\frac{(c+di)(a-bi)}{a^2+b^2}.
$$

关键点：分母 $a^2+b^2>0$，只要 $a+bi\ne 0$。

### 二次公式

$$
ax^2+bx+c=0,\qquad a\ne 0,
$$

$$
x=\frac{-b\pm\sqrt{b^2-4ac}}{2a}.
$$

当 $b^2-4ac<0$ 时，在复数中仍可开方。

### 代数基本定理

若
$$
p(z)=a_nz^n+a_{n-1}z^{n-1}+\cdots+a_1z+a_0,
\qquad a_n\ne 0,
$$
则 $p(z)=0$ 在复数中有 $n$ 个根，计重数。

### 极坐标形式

$$
z=x+iy=r(\cos\theta+i\sin\theta),
$$

$$
x=r\cos\theta,\qquad y=r\sin\theta,
$$

$$
r=\sqrt{x^2+y^2},\qquad \theta=\arctan\frac yx
\quad\text{（有象限和 $2\pi$ 周期歧义）}.
$$

### 极坐标下乘法

若
$$
z_1=r_1(\cos\theta_1+i\sin\theta_1),\qquad
z_2=r_2(\cos\theta_2+i\sin\theta_2),
$$
则
$$
z_1z_2=r_1r_2\bigl(\cos(\theta_1+\theta_2)+i\sin(\theta_1+\theta_2)\bigr).
$$

所以：

- 长度相乘；
- 角度相加。

### 乘以固定复数的几何意义

若 $\alpha=r(\cos\theta+i\sin\theta)$，则
$$
z\mapsto \alpha z
$$
表示：

- 将长度缩放 $r$ 倍；
- 逆时针旋转 $\theta$。

特别地，$\alpha=\cos\theta+i\sin\theta$ 对应旋转矩阵
$$
\begin{pmatrix}
\cos\theta & -\sin\theta\\
\sin\theta & \cos\theta
\end{pmatrix}.
$$

### 复指数函数

$$
e^z=\sum_{n=0}^\infty \frac{z^n}{n!}.
$$

实情形：
$$
e^x=\sum_{n=0}^\infty \frac{x^n}{n!}.
$$

课堂在此处结束前，教师预告复指数与三角函数会有惊人联系。

---

## 逐段讲解

### 1. 课程行政信息

录音和黑板给出的课程信息如下：

- 上课时间与地点：每周二、周四 8:30–9:45，LGRT 171。
- Office hours：周三 7–8 PM（Zoom，链接见 Canvas）；周四 3–4 PM（地点见 Canvas）。
- 作业：每周四 11:59 PM 前提交到 Gradescope；HW1 截止日期为 9/17。
- Midterm 1：周三 10/14，7–9 PM，GSMN 152。
- Midterm 2：周三 11/18，7–9 PM；地点见课程大纲或 Canvas。
- Final：周四 12/17，8–10 AM，LGRT 171。
- 成绩构成：作业 30%，两次期中各 20%，期末 30%。
- 教材：*Complex Analysis for Mathematics and Engineering*；黑板画面未完整显示作者姓名。教师不会严格按教材顺序讲授，教材主要供参考。
- 第一节课的主要任务是介绍课程并概览复数、线性代数联系和复函数的几何。

---

### 2. 复数是什么：从形式表达式到平面点

教师从最基本的问题开始：“什么是复数？”

一种理解方式：

$$
a+bi,\qquad a,b\in\mathbb R.
$$

其中：

- $a$ 是实部；
- $b$ 是虚部；
- $i$ 最初可以看作一个形式符号；
- 核心规则是
$$
i^2=-1.
$$

复数可以等同于实数有序对 $(a,b)$，因此对应平面 $\mathbb R^2$ 中的点。也就是说，复数的集合在“点集”层面就是平面，但额外带有由 $i^2=-1$ 决定的乘法结构。

在这个观点下：

- 实数 $a$ 对应 $a+0i$；
- 实数轴是复平面中的 $x$ 轴；
- 虚轴是 $y$ 轴。

---

### 3. 复数的算术

#### 加法

加法很自然：

$$
(a+bi)+(c+di)=(a+c)+(b+d)i.
$$

几何上就是向量加法，也就是平行四边形法则。

#### 乘法

教师强调只需要知道：

$$
i^2=-1,
$$

再加上通常的算术规则。

展开：

$$
(a+bi)(c+di)
=ac+adi+bci+bdi^2.
$$

因为 $i^2=-1$，所以

$$
=ac+adi+bci-bd
=(ac-bd)+(ad+bc)i.
$$

教师提到“foil”是英语中的说法；他来自英国，英国不这么叫，但可以接受。这里的关键不是记忆首尾内外，而是使用分配律和 $i^2=-1$。

#### 除法与共轭

除法是“惊喜”：除以非零复数也可以。

考虑

$$
\frac1{a+bi}.
$$

方法是上下同时乘以共轭：

$$
\frac1{a+bi}
=\frac{a-bi}{(a+bi)(a-bi)}.
$$

分母：

$$
(a+bi)(a-bi)=a^2-(bi)^2=a^2-b^2i^2.
$$

因为 $i^2=-1$，所以

$$
a^2-b^2(-1)=a^2+b^2.
$$

因此

$$
\frac1{a+bi}
=\frac{a-bi}{a^2+b^2}.
$$

为什么要求 $a+bi\ne 0$？因为 $a+bi=0$ 等价于 $(a,b)=(0,0)$，此时 $a^2+b^2=0$，不能作分母。反过来，只要 $a+bi\ne 0$，就有 $a^2+b^2>0$。

因此，复数构成一个域：有加法、乘法、除法，并满足通常算术性质。

> 常见错误：
> - 忘记 $i^2=-1$，把 $bdi^2$ 写成 $+bdi^2$ 后不化简；
> - 除法时只乘分子或只乘分母；
> - 忘记共轭是改变虚部符号：$\overline{a+bi}=a-bi$，不是 $-a-bi$。

---

### 4. 为什么会有复数：二次方程

教师回顾二次方程：

$$
ax^2+bx+c=0,\qquad a\ne 0.
$$

先除以 $a$：

$$
x^2+\frac ba x+\frac ca=0.
$$

配方法：

$$
\left(x+\frac b{2a}\right)^2
-\frac{b^2}{4a^2}+\frac ca=0.
$$

于是

$$
\left(x+\frac b{2a}\right)^2
=\frac{b^2}{4a^2}-\frac ca
=\frac{b^2-4ac}{4a^2}.
$$

因此

$$
x+\frac b{2a}
=\pm\frac{\sqrt{b^2-4ac}}{2a}.
$$

所以

$$
x=\frac{-b\pm\sqrt{b^2-4ac}}{2a}.
$$

问题出现在 $b^2-4ac<0$ 时：实数中不能开负数的平方根。但在复数中，可以。

例子：

$$
x^2+2x+5=0.
$$

这里 $a=1,b=2,c=5$，判别式

$$
b^2-4ac=4-20=-16.
$$

二次公式给出

$$
x=\frac{-2\pm\sqrt{-16}}2.
$$

而

$$
\sqrt{-16}=\sqrt{16}\sqrt{-1}=4i.
$$

所以

$$
x=\frac{-2\pm 4i}{2}=-1\pm 2i.
$$

几何解释：

实函数
$$
y=ax^2+bx+c
$$
的图像是抛物线。若 $a>0$，开口向上，最小值出现在
$$
x=-\frac b{2a}.
$$
最小值高度与
$$
\frac{4ac-b^2}{4a}
$$
有关。若 $4ac-b^2>0$，即 $b^2-4ac<0$，抛物线不与 $x$ 轴相交，因此没有实根。但在复平面上，方程仍有根。

教师强调：这只是复数最早出现的动机之一，但远远不是全部。

---

### 5. 代数基本定理

教师接着提到代数基本定理：

若
$$
p(z)=a_nz^n+a_{n-1}z^{n-1}+\cdots+a_1z+a_0,
\qquad a_n\ne 0,
$$
则方程
$$
p(z)=0
$$
在复数中有 $n$ 个根，计重数。

例如二次方程：

- 通常有两个复根；
- 若有重根，则说“两个根计重数”；
- 教师口中说的是“two in quotes”，即可能是一个根但重数为 2。

教师说这是一个很深的定理，不容易证明；本课程中会证明一个版本，但不是完全初等的证明。

> 边界与常见错误：
> - “$n$ 个根”必须计重数；
> - 系数可以是实数，也可以推广到复数；
> - 最高次项系数 $a_n\ne 0$，否则次数不是 $n$；
> - 不是所有高次方程都能像二次方程那样用根式显式解出。

---

### 6. 复数与线性代数：对角化

教师把代数基本定理与线性代数联系起来。

考虑实矩阵 $A$，$n\times n$，定义线性变换
$$
T:\mathbb R^n\to\mathbb R^n,\qquad T(x)=Ax.
$$

线性代数中希望“对角化”：找新坐标 $y_1,\dots,y_n$，使变换变成
$$
(y_1,\dots,y_n)\mapsto(\lambda_1y_1,\dots,\lambda_ny_n).
$$

也就是矩阵变成对角矩阵：
$$
\begin{pmatrix}
\lambda_1 & & \\
& \ddots & \\
& & \lambda_n
\end{pmatrix}.
$$

这些 $\lambda_i$ 是特征值，满足特征方程
$$
\det(A-\lambda I)=0.
$$

展开后得到关于 $\lambda$ 的 $n$ 次多项式方程。实数上不一定有 $n$ 个实根；但在复数上，由代数基本定理，总能得到 $n$ 个复根，计重数。

教师说“most matrices”在复数上可以对角化，但严格说还需要额外条件。一个充分条件是特征值互不相同，即特征方程有 $n$ 个不同根。

> 注意：
> - 转录中教师说“most matrices are diagonalized”，这是口语化说法；
> - 严格条件包括可对角化条件，不只是有 $n$ 个复特征值；
> - 若特征值有重根，未必能对角化。

---

### 7. 旋转矩阵例子

教师给出一个 $2\times 2$ 矩阵：
$$
A=
\begin{pmatrix}
\cos\theta & -\sin\theta\\
\sin\theta & \cos\theta
\end{pmatrix}.
$$

它作用在 $\mathbb R^2$ 上：
$$
\begin{pmatrix}x\\y\end{pmatrix}
\mapsto
\begin{pmatrix}
\cos\theta & -\sin\theta\\
\sin\theta & \cos\theta
\end{pmatrix}
\begin{pmatrix}x\\y\end{pmatrix}.
$$

几何意义：逆时针旋转 $\theta$。

- 第一列是 $e_1=(1,0)$ 的像：
$$
(\cos\theta,\sin\theta).
$$
- 第二列是 $e_2=(0,1)$ 的像：
$$
(-\sin\theta,\cos\theta).
$$

这两个向量长度仍为 1，且互相垂直。点积为 0。

当 $\theta\not\equiv 0,\pi\pmod{2\pi}$ 时，这个非平凡旋转没有实特征向量：任何非零实向量旋转后都不会变成自身的实数倍，因此没有实特征值。边界情形要单独处理：$\theta\equiv 0$ 时 $A=I$，$\theta\equiv\pi$ 时 $A=-I$；这两种情形中的任意非零实向量都是特征向量。

但求特征值：

$$
\det(A-\lambda I)=0.
$$

计算：

$$
A-\lambda I=
\begin{pmatrix}
\cos\theta-\lambda & -\sin\theta\\
\sin\theta & \cos\theta-\lambda
\end{pmatrix}.
$$

行列式：

$$
(\cos\theta-\lambda)^2-(-\sin\theta)(\sin\theta)
=(\cos\theta-\lambda)^2+\sin^2\theta.
$$

展开：

$$
\cos^2\theta-2\lambda\cos\theta+\lambda^2+\sin^2\theta
=\lambda^2-2\lambda\cos\theta+1.
$$

所以特征方程：

$$
\lambda^2-2\lambda\cos\theta+1=0.
$$

二次公式：

$$
\lambda=\frac{2\cos\theta\pm\sqrt{4\cos^2\theta-4}}2
=\cos\theta\pm\sqrt{\cos^2\theta-1}.
$$

因为
$$
\cos^2\theta-1=-\sin^2\theta,
$$
所以
$$
\lambda=\cos\theta\pm i\sin\theta.
$$

也就是
$$
\lambda=e^{\pm i\theta}
\quad\text{（用课堂预告的复指数记号）}.
$$

因此，在复数上，这个旋转矩阵可以对角化，特征值为
$$
\cos\theta+i\sin\theta,\qquad \cos\theta-i\sin\theta.
$$

教师指出：这类观察在重复应用线性变换、动力系统、Markov 链等应用中非常重要。

> 常见错误：
> - 误以为旋转矩阵有实特征值；
> - 计算行列式时忘记 $-\sin\theta$ 与 $\sin\theta$ 的乘积为 $-\sin^2\theta$，减去后变 $+\sin^2\theta$；
> - 忘记 $\cos^2\theta+\sin^2\theta=1$。

---

### 8. 复数的几何：极坐标与乘法

教师说笛卡尔坐标下的乘法公式不直观。更好的方式是极坐标。

设
$$
z=x+iy.
$$

极坐标：
$$
x=r\cos\theta,\qquad y=r\sin\theta.
$$

因此
$$
z=r(\cos\theta+i\sin\theta).
$$

其中：

- $r=\sqrt{x^2+y^2}$ 是到原点距离；
- $\theta$ 是从正 $x$ 轴逆时针测量的角度。

教师提醒：$\theta=\arctan(y/x)$ 有象限和 $2\pi$ 周期歧义；在右半平面 $x>0$ 时较简单。

现在取
$$
z_1=r_1(\cos\theta_1+i\sin\theta_1),\qquad
z_2=r_2(\cos\theta_2+i\sin\theta_2).
$$

相乘：

$$
z_1z_2
=r_1r_2(\cos\theta_1+i\sin\theta_1)(\cos\theta_2+i\sin\theta_2).
$$

展开：

实部：
$$
\cos\theta_1\cos\theta_2-\sin\theta_1\sin\theta_2
=\cos(\theta_1+\theta_2).
$$

虚部：
$$
\sin\theta_1\cos\theta_2+\cos\theta_1\sin\theta_2
=\sin(\theta_1+\theta_2).
$$

所以
$$
z_1z_2
=r_1r_2\bigl(\cos(\theta_1+\theta_2)+i\sin(\theta_1+\theta_2)\bigr).
$$

结论：

- 长度相乘：$r=r_1r_2$；
- 角度相加：$\theta=\theta_1+\theta_2$。

这和笛卡尔坐标下那个“丑陋公式”是同一件事，但几何意义清楚得多。

---

### 9. 乘以固定复数的几何意义

设固定复数
$$
\alpha=r(\cos\theta+i\sin\theta).
$$

考虑函数
$$
f:\mathbb C\to\mathbb C,\qquad f(z)=\alpha z.
$$

几何上：

- 先把长度乘以 $r$；
- 再逆时针旋转 $\theta$。

特别地，若
$$
\alpha=\cos\theta+i\sin\theta,
$$
即 $r=1$，则 $f(z)=\alpha z$ 就是逆时针旋转 $\theta$。

这与前面的旋转矩阵完全对应：
$$
\begin{pmatrix}
\cos\theta & -\sin\theta\\
\sin\theta & \cos\theta
\end{pmatrix}.
$$

因此，二维旋转在复数中变成非常简单的操作：乘以一个复数。

---

### 10. 复函数：为什么不能直接画图

课程真正主题是复数的微积分。

考虑函数
$$
f:\Omega\subseteq\mathbb C\to\mathbb C.
$$

如果把 $\mathbb C$ 看成 $\mathbb R^2$，那么
$$
f:\mathbb R^2\to\mathbb R^2.
$$

因此：

- 有两个自变量；
- 有两个因变量；
- 图像在四维空间中。

教师说他自己也很难可视化 $\mathbb R^4$。所以不能像实函数 $y=f(x)$ 那样画图并“感觉理解了这个函数”。

需要换一种方式理解复函数，类似线性代数中理解 $\mathbb R^2\to\mathbb R^2$ 的线性变换：不画图像，而是看几何作用。

---

### 11. 例子：$z\mapsto z^2$

考虑
$$
f(z)=z^2.
$$

若 $z=x+iy$，则
$$
z^2=(x+iy)^2=x^2-y^2+2xyi.
$$

但更好的方式是极坐标：
$$
z=r(\cos\theta+i\sin\theta).
$$

则
$$
z^2=r^2(\cos(2\theta)+i\sin(2\theta)).
$$

因此：

- 长度平方：$r\mapsto r^2$；
- 角度加倍：$\theta\mapsto 2\theta$。

这是前面“长度相乘、角度相加”的特例，因为 $z^2=z\cdot z$。

教师强调：同一个函数 $x\mapsto x^2$，在复数中行为更丰富。

#### 区域例子：右半平面在 $z^2$ 下的像

取区域
$$
U=\{z=x+iy\in\mathbb C:x>0\}.
$$

也就是右半平面，不包含虚轴。

用极坐标描述：

- $r>0$ 任意；
- $\theta\in(-\pi/2,\pi/2)$。

因为 $x>0$ 对应角度严格在 $-\pi/2$ 与 $\pi/2$ 之间。

在 $z\mapsto z^2$ 下：

- $r\mapsto r^2$，仍可取得所有正长度；
- $\theta\mapsto 2\theta$，所以
$$
2\theta\in(-\pi,\pi).
$$

因此像为：
$$
f(U)=\mathbb C\setminus(-\infty,0].
$$

也就是整个复平面去掉非正实轴。这里必须连原点一起排除：$0\notin U$，而 $z^2=0$ 只可能来自 $z=0$。

教师说：如果把边界也算进去，可能会得到不同结果；这里 $x>0$ 是严格不等式，所以负实轴被去掉。

> 常见错误：
> - 忘记角度加倍后会覆盖到 $-\pi$ 到 $\pi$；
> - 忽略 $x>0$ 是严格不等式，因此边界是否包含要小心；
> - 把“去掉负实轴”误写成“去掉正实轴”。

---

### 12. 复指数函数

教师最后开始讲复指数函数。

实函数：
$$
f(x)=e^x.
$$

图像是指数增长。

问题：如何把 $e^x$ 扩展到复数？

一种稳健方式是用幂级数：
$$
e^x=\sum_{n=0}^\infty \frac{x^n}{n!}.
$$

在复数中直接定义：
$$
e^z=\sum_{n=0}^\infty \frac{z^n}{n!}.
$$

教师说需要定义复数中的极限，但这和实数情形完全类似。本课程中会称这个函数为 $e^z$。

实际计算时，因为 $n!$ 增长很快，截断到不太大的 $N$ 就已经是很好的近似。

教师预告：在通常微积分中，指数函数和三角函数看起来毫无关系：

- $e^x$ 指数增长；
- $\sin x,\cos x$ 振荡、有界。

但在复数中，它们之间会有惊人联系。课堂在这里结束，后续会展开。

---

## 容易混淆的条件、结论边界与常见错误

1. **$i^2=-1$ 是核心规则**
   - 不是 $i=\sqrt{-1}$ 这种容易引起符号歧义的表述；
   - 计算中必须把 $i^2$ 化为 $-1$。

2. **除法要求分母非零**
   - $a+bi\ne 0$ 等价于 $a^2+b^2>0$；
   - 若 $a+bi=0$，则不能除以它。

3. **共轭**
   - $\overline{a+bi}=a-bi$；
   - 只改变虚部符号，不改变实部符号。

4. **代数基本定理计重数**
   - “$n$ 个根”必须说“计重数”；
   - 重根情形不能简单说有 $n$ 个不同根。

5. **实矩阵未必能实对角化，但复数上更容易**
   - 有 $n$ 个复特征值不代表一定能对角化；
   - 特征值互不相同是充分条件；
   - 重特征值需要额外判断。

6. **极坐标角度有歧义**
   - $\theta$ 可以加 $2\pi$；
   - $\arctan(y/x)$ 只在特定象限直接正确；
   - 乘法中角度相加要小心模 $2\pi$。

7. **$z^2$ 把角度加倍**
   - 右半平面角度范围 $(-\pi/2,\pi/2)$；
   - 加倍后 $(-\pi,\pi)$；
   - 像是复平面去掉非正实轴 $(-\infty,0]$。

8. **复函数图像在四维**
   - 不能像实函数那样直接画图；
   - 要借助几何作用、极坐标、区域映射来理解。

9. **复指数函数**
   - 用幂级数定义；
   - 需要复数极限概念；
   - 与三角函数的关系是后续重点，课堂只作预告。

---

## 复习清单

- [ ] 能写出复数的一般形式 $a+bi$，并解释 $i^2=-1$。
- [ ] 能熟练进行复数加法、乘法。
- [ ] 能写出共轭并解释为什么除法时乘共轭有效。
- [ ] 能推导
  $$
  \frac1{a+bi}=\frac{a-bi}{a^2+b^2}.
  $$
- [ ] 能说明为什么 $a+bi\ne 0$ 等价于 $a^2+b^2>0$。
- [ ] 能配方法推导二次公式。
- [ ] 能解判别式为负的二次方程，并写成复根。
- [ ] 能陈述代数基本定理，并强调“计重数”。
- [ ] 能解释线性代数中为什么要用复数求特征值。
- [ ] 能求旋转矩阵的特征值：
  $$
  \lambda=\cos\theta\pm i\sin\theta.
  $$
- [ ] 能写出极坐标形式
  $$
  z=r(\cos\theta+i\sin\theta).
  $$
- [ ] 能证明极坐标下乘法：长度相乘、角度相加。
- [ ] 能解释乘以 $\alpha=r(\cos\theta+i\sin\theta)$ 的几何意义。
- [ ] 能分析 $z\mapsto z^2$ 对长度和角度的作用。
- [ ] 能求右半平面在 $z^2$ 下的像。
- [ ] 能写出复指数函数的幂级数定义。
- [ ] 知道后续会讲复指数与三角函数的关系。

---

## 练习方向

1. **复数算术**
   - 计算 $(3+4i)(2-5i)$。
   - 计算 $\dfrac{1}{1+i}$、$\dfrac{3+2i}{1-i}$。
   - 验证 $\overline{z_1z_2}=\overline{z_1}\,\overline{z_2}$。

2. **二次方程**
   - 解 $x^2+2x+5=0$。
   - 解 $x^2-4x+13=0$。
   - 用配方法重新推导二次公式。

3. **代数基本定理**
   - 说明“$n$ 次多项式有 $n$ 个复根，计重数”中的“计重数”是什么意思。
   - 举一个重根例子，例如 $(z-1)^2=0$。

4. **线性代数联系**
   - 求旋转矩阵
     $$
     \begin{pmatrix}
     \cos\theta & -\sin\theta\\
     \sin\theta & \cos\theta
     \end{pmatrix}
     $$
     的特征值和特征向量。
   - 说明非平凡情形 $\theta\not\equiv 0,\pi\pmod{2\pi}$ 下为什么没有实特征向量，并分别处理 $\theta\equiv 0$ 与 $\theta\equiv\pi$。

5. **极坐标与几何**
   - 将 $1+i$、$-\sqrt3+i$ 写成极坐标形式。
   - 计算 $(\cos\alpha+i\sin\alpha)(\cos\beta+i\sin\beta)$。
   - 解释乘以 $i$ 的几何意义。

6. **复函数**
   - 描述 $z\mapsto z^2$ 对单位圆 $|z|=1$ 的作用。
   - 描述 $z\mapsto z^2$ 对右半平面 $x>0$ 的作用。
   - 描述 $z\mapsto z^3$ 对角度的作用。
   - 用幂级数计算 $e^{i\theta}$ 的前几项，观察与 $\cos\theta+i\sin\theta$ 的关系。

7. **复指数预告**
   - 写出 $e^{i\theta}$ 的幂级数。
   - 把实部和虚部分开，观察是否出现 $\cos\theta$ 和 $\sin\theta$ 的幂级数。
   - 这是下一阶段课程的重要动机。

---

## 尚需对照 Canvas 或课程大纲的信息

- Midterm 2 的教室和周四线下 office hour 的地点。
- 教材作者姓名和课程指定版本；课堂只确认书名，并说明任意版本均可作为参考。
- 是否允许计算器等考试规则，本节课没有说明。
- 复指数与三角函数的具体关系，本节课只作预告。
