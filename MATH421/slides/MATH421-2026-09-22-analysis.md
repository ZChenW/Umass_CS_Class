# MATH 421 — 2026-09-22：Affine maps 与集合的像

**日期：** 2026-09-22  
**时长：** 75 分钟  
**主题：** More examples, affine linear transformations, images of subsets under functions

---

## 资料与证据说明

本节笔记依据以下材料整理：

- **Echo360 Video 1：** 全程显示 HDMI USB-C No Signal，无可用画面内容。
- **Echo360 Video 2：** 1280x720 教室黑板录像。已人工抽查 5、10、15、20、25、30、35、40、45、50、55、60、65、70、73 分钟。以下内容以该黑板录像为准。
- **Echo360 独立 audio track：** 完整 75 分钟，但几乎全程为约 -75 dB 的静音/底噪，没有可用课堂语音。Whisper 因此产生幻觉，不能作为课堂转录。因此，本笔记**没有可靠的 audio transcript**，不记录教师原话、语气、提问或时间戳。
- **教材交叉核对：** Brown and Churchill, *Complex Variables and Applications* 的 linear transformation 小节。

> **说明：** 本文中“课堂板书”指 Video 2 中可核对的黑板内容；“补充说明”是编者为了复习方便加入的解释，不属于课堂证据。

---

## 知识地图

本节围绕三个层次展开：

1. **回顾 complex functions：** $z^2$、$e^z$、injective/surjective/bijective、inverse、$\operatorname{Log}z$、$\sqrt z$。
2. **Affine linear transformations：** $f(z)=\alpha z+\beta$，$\alpha\ne0$。包括 translation、scaling、rotation、fixed point 分类、orientation 与 similarity 性质。
3. **Images of subsets：** 给定 $f$ 与 $A\subset U$，求
   $$f(A)=\{f(z):z\in A\}.$$
   重点例子：$z^2$ 对第一象限、affine map 对右半平面、$z^2$ 对 vertical/horizontal lines。

一个反复出现的策略是：**若 inverse 可用，令 $w=f(z)$，解出 $z=f^{-1}(w)$，把 $z\in A$ 的条件改写成 $w$ 的条件。** 若不能显式求 inverse，则 parametrize boundary 或 set，再消去参数。

---

## 1. 回顾与今日主题

课堂开头回顾上节 complex functions，包括：

- $z^2$
- $e^z$
- injective / surjective / bijective
- inverse
- $\operatorname{Log}z$
- $\sqrt z$

今日主题：

- 更多 examples；
- affine linear transformations；
- images of subsets under functions。

课堂还提到，reciprocal map
$$f(z)=\frac1z$$
最适合在 Riemann sphere
$$\widehat{\mathbb C}=\mathbb C\cup\{\infty\}$$
和 stereographic projection 下理解，但本节没有展开细节。

> **补充说明：** 这句话的作用是提示后续方向，而不是本节的计算重点。本节实际计算集中在 affine maps 与 $z^2$。

---

## 2. Affine linear transformations

### 2.1 定义

课堂给出 affine map：
$$f:\mathbb C\to\mathbb C,\qquad f(z)=\alpha z+\beta,$$
其中
$$\alpha,\beta\in\mathbb C,\qquad \alpha\ne0.$$

### 2.2 基本情形

若 $\alpha=1$，则
$$f(z)=z+\beta,$$
这是 translation by $\beta$。

若 $\beta=0$，则
$$f(z)=\alpha z.$$
写
$$\alpha=re^{i\theta},\qquad r>0,$$
其作用为：

- 以原点为中心按 $r$ scaling；
- 再 counterclockwise rotation $\theta$。

任意 affine map 可写成两步：
$$z\mapsto \alpha z\mapsto \alpha z+\beta.$$

### 2.3 保持 orientation 与 similarities

课堂指出：affine transformations 保持 orientation，并且是 similarities；三角形映成相似三角形。

> **补充说明：** “保持 orientation” 指不反射、不翻转。若允许 $\alpha=0$ 或共轭型映射，性质会不同；这里 $\alpha\ne0$ 且为复乘法，因此是 direct similarity。

### 2.4 Fixed point 分类

另一种分类方式：

- 若 $\alpha=1$，$f$ 是 translation；
- 若 $\alpha\ne1$，唯一 fixed point 为
  $$\gamma=\frac{\beta}{1-\alpha}.$$

并且可写成
$$f(z)=\alpha(z-\gamma)+\gamma.$$

因此几何上：

1. 先把 $\gamma$ 平移到 $0$；
2. 再绕 $0$ 做 rotation/scaling；
3. 再平移回 $\gamma$。

等价地说，这是以 $\gamma$ 为中心的 rotation/scaling。

### 2.5 黑板 remark

黑板给出一个 remark，证明以后给：

若
$$f:\mathbb C\to\mathbb C$$
是 bijection 且 complex differentiable，则 $f$ 是 affine linear transformation
$$f(z)=\alpha z+\beta.$$

板书对比 real case：bijective differentiable
$$f:\mathbb R\to\mathbb R$$
不一定 affine。

> **补充说明：** 这个 remark 是复分析中“刚性”现象的典型例子。实变量中可通过单调光滑函数构造许多双射，但复可微且整体双射的条件强得多。

---

## 3. Images of subsets：定义与一般方法

### 3.1 定义

若
$$f:U\to\mathbb C,\qquad A\subset U,$$
则
$$f(A)=\{f(z):z\in A\}\subset\mathbb C.$$

### 3.2 一般求法

课堂给出一般策略：

- 若 inverse 可用，令
  $$w=f(z),$$
  解出
  $$z=f^{-1}(w),$$
  把 $z\in A$ 的条件改写成 $w$ 的条件。
- 若不能显式求 inverse，可 parametrize boundary 或 set，并消去参数。

---

## 4. Worked Example 1：$f(z)=z^2$ 对第一象限的像

### 4.1 题目

设
$$f(z)=z^2,$$
$A$ 为第一象限。

### 4.2 课堂做法

板书建议 domain 与 codomain 都用 polar coordinates。

若开象限：
$$0<\theta<\frac{\pi}{2},$$
则
$$w=r^2e^{i2\theta}.$$
其 argument 满足
$$0<2\theta<\pi.$$
所以 image 是上半平面。

### 4.3 边界条件化说明

黑板上的集合条件位于镜头边缘，无法可靠辨认不等号是否带等号，因此这里**不擅自固定开闭**；应从题目中 $A$ 的原始定义读取。

例如：

- 若
  $$A=\{re^{i\theta}:r>0,\ 0<\theta<\pi/2\},$$
  则
  $$f(A)=\{w:\operatorname{Im}w>0\}.$$
- 若 $A=\{x+iy:x\ge 0,\ y\ge 0\}$，则 $f(A)$ 是闭上半平面；正实轴平方后给非负实轴，正虚轴平方后给非正实轴。
- 若只包含其中一条边界射线，则 image 只包含实轴相应的一半。

> **补充说明：** $z=0$ 是否属于 $A$ 也会影响 $w=0$ 是否属于 image。若 $A$ 不含 $0$，则 $w=0$ 不在 image 中。

---

## 5. Worked Example 2：Affine map 对右半平面的像

### 5.1 题目

$$f(z)=(1+i)z+(2+3i),\qquad A=\{x+iy:x>0\}.$$

### 5.2 求 inverse

令
$$w=u+iv.$$
利用 inverse：
$$z=f^{-1}(w)=\frac{w-(2+3i)}{1+i}.$$

计算：
$$z=\frac12(1-i)w-\frac12(5+i).$$

因此
$$z=\frac12(u+v-5)+\frac{i}{2}(-u+v-1).$$

### 5.3 改写条件

条件
$$\operatorname{Re}z>0$$
等价于
$$u+v>5.$$
所以
$$f(A)=\{u+iv:u+v>5\}.$$

### 5.4 几何解释

边界
$$u+v=5$$
斜率为 $-1$。

并且
$$f(0)=2+3i$$
位于边界上。

几何上：

1. 先乘
   $$1+i=\sqrt2 e^{i\pi/4},$$
   即 scale $\sqrt2$、CCW rotate $\pi/4$；
2. 再平移 $2+3i$。

> **补充说明：** 右半平面是 convex，affine map 保持 convexity 与 orientation，因此 image 仍是半平面。边界直线 $x=0$ 映为 $u+v=5$。

---

## 6. Worked Example 3：$f(z)=z^2$ 对直线的像

### 6.1 基本分解

写
$$z=x+iy,\qquad w=u+iv.$$
则
$$u=x^2-y^2,\qquad v=2xy.$$

### 6.2 Vertical line $L_c=\{x=c\}$

令
$$z=c+iy.$$
则
$$u=c^2-y^2,\qquad v=2cy.$$

若 $c\ne0$，消去
$$y=\frac{v}{2c}$$
得
$$u=c^2-\frac{v^2}{4c^2},$$
即
$$v^2=-4c^2(u-c^2).$$
这是顶点
$$(c^2,0)$$
向左开的 parabola。

若 $c=0$，则
$$w=-y^2,$$
image 是 nonpositive real axis。

### 6.3 Horizontal line $M_d=\{y=d\}$

相似计算：令
$$z=x+id.$$
则
$$u=x^2-d^2,\qquad v=2dx.$$

若 $d\ne0$，
$$u=\frac{v^2}{4d^2}-d^2,$$
即
$$v^2=4d^2(u+d^2).$$
这是顶点
$$(-d^2,0)$$
向右开的 parabola。

若 $d=0$，image 是 nonnegative real axis。

> **补充说明：** 这两组抛物线说明 $z^2$ 把正交直线族映为两族抛物线。$c=0$ 与 $d=0$ 是退化情形，分别对应负实轴与正实轴。

---

## 7. 常见错误

1. **把 affine map 与 linear map 混为一谈。**  
   $f(z)=\alpha z+\beta$ 中若 $\beta\ne0$，它不是 linear map，而是 affine map。

2. **忘记 $\alpha\ne0$。**  
   若 $\alpha=0$，映射退化为常数，不是 bijection，也不保持 orientation。

3. **fixed point 公式写错。**  
   若 $\alpha\ne1$，
   $$\gamma=\frac{\beta}{1-\alpha}.$$
   注意分母是 $1-\alpha$，不是 $\alpha-1$。

4. **求 image 时直接对 $A$ 做几何想象，却不改写条件。**  
   稳妥方法是令 $w=f(z)$，解出 $z=f^{-1}(w)$，再翻译条件。

5. **Example 1 中擅自固定开闭。**  
   第一象限是否包含边界，取决于 $A$ 的定义。开象限给上半平面；边界包含版本要相应包含端点。

6. **$z^2$ 对直线消参时忽略 $c=0$ 或 $d=0$。**  
   若 $c=0$，不能除以 $2c$；此时 image 是 nonpositive real axis。若 $d=0$，image 是 nonnegative real axis。

7. **把 parabola 开口方向弄反。**  
   Vertical line $x=c$ 给向左开的 parabola；horizontal line $y=d$ 给向右开的 parabola。

8. **误以为 audio track 有课堂语音。**  
   本节的 audio track 几乎全程静音/底噪，Whisper 输出不可信。内容只能以 Video 2 黑板为准。

---

## 8. 复习清单

- [ ] 能写出 affine map 定义：$f(z)=\alpha z+\beta$，$\alpha\ne0$。
- [ ] 能解释 $\alpha=1$ 时是 translation；$\beta=0$ 时是 scaling + rotation。
- [ ] 能写出 $\alpha=re^{i\theta}$ 的几何作用。
- [ ] 能说明 affine transformations 保持 orientation，并且是 similarities。
- [ ] 能由 $\alpha\ne1$ 求 fixed point
  $$\gamma=\frac{\beta}{1-\alpha}.$$
- [ ] 能写出
  $$f(z)=\alpha(z-\gamma)+\gamma,$$
  并解释其几何步骤。
- [ ] 能复述黑板 remark：复可微双射必为 affine；实变量情形不同。
- [ ] 能写出
  $$f(A)=\{f(z):z\in A\}.$$
- [ ] 能对 $f(z)=z^2$ 与第一象限，用 polar coordinates 求 image，并条件化处理开闭边界。
- [ ] 能对
  $$f(z)=(1+i)z+(2+3i)$$
  与右半平面，求 inverse 并得到
  $$f(A)=\{u+iv:u+v>5\}.$$
- [ ] 能对 $z^2$ 与 vertical line $x=c$，得到
  $$v^2=-4c^2(u-c^2),$$
  并说明 $c=0$ 的退化情形。
- [ ] 能对 $z^2$ 与 horizontal line $y=d$，得到
  $$v^2=4d^2(u+d^2),$$
  并说明 $d=0$ 的退化情形。
- [ ] 能区分课堂板书内容与“补充说明”。

---

## 9. 教材交叉核对

Brown and Churchill, *Complex Variables and Applications* 的 linear transformation 小节同样说明：

$$w=Az+B$$
是
$$Z=Az$$
与
$$w=Z+B$$
的 composition。

其中：

- $Az$ 表示 scaling 与 rotation；
- $+B$ 表示 translation。

这与课堂板书中“任意 affine map 可写成 $z\mapsto\alpha z\mapsto\alpha z+\beta$”一致。

---

## 10. 小结

本节从 complex functions 的回顾出发，重点讨论 affine linear transformations 与 images of subsets。核心公式是
$$f(z)=\alpha z+\beta,\qquad \alpha\ne0.$$
几何上，它由 scaling、rotation、translation 组成；若 $\alpha\ne1$，也可视为以 fixed point $\gamma$ 为中心的 rotation/scaling。

求 image 的一般方法是：令 $w=f(z)$，解出 $z=f^{-1}(w)$，把 $z\in A$ 的条件改写成 $w$ 的条件。三个 worked examples 分别展示了：

1. $z^2$ 把第一象限映为上半平面，边界开闭需条件化；
2. affine map 把右半平面映为半平面 $u+v>5$；
3. $z^2$ 把 vertical/horizontal lines 映为抛物线，并处理退化情形。

最后，本节没有可靠 audio transcript；所有内容以 Video 2 黑板录像为准。
