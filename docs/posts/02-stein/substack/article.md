# The Quiet Theorems No. 02: Stein’s lemma

*Gaussian integration by parts needs only absolute continuity and an integrable derivative, and it singles out the Gaussian*

> **TL;DR.** For a standard Gaussian $Z$, integrating by parts against the density gives $\mathbb{E}[Zg(Z)]=\mathbb{E}[g'(Z)]$. Stein (1981) proved it for every $g$ that is the integral of its derivative with $\mathbb{E}|g'(Z)|<\infty$: no growth condition, and no continuity of $g'$. The identity also runs backwards: a random variable that satisfies it for every bounded $g$ with a bounded continuous derivative must be standard Gaussian (Stein, 1986), so a single identity characterises the distribution.

[PDF attachment: *The Quiet Theorems No. 02: Stein’s lemma (PDF)*. Full proofs, references and the numerical-check code.]

## Setup and notation

Let $Z\sim\mathcal{N}(0,1)$ on a probability space $(\Omega,\mathcal F,\mathbb{P})$, and let $W$ be a real random variable whose law is not specified.

1. $\varphi(z)=(2\pi)^{-1/2}e^{-z^2/2}$, $\Phi$: density and CDF of $Z$;
2. $g'$: derivative of $g$ (almost everywhere);
3. $C_b$: bounded continuous functions on $\mathbb{R}$;
4. $C_b^1$: functions in $C_b$ with derivative in $C_b$;
5. $\|h\|=\sup_x|h(x)|$: supremum norm;
6. $Nh=\mathbb{E}h(Z)$: Gaussian mean of $h\in C_b$;
7. $D_g(W)=\mathbb{E}[Wg(W)]-\mathbb{E}[g'(W)]$: defect of $W$ at $g$.

The density satisfies $\varphi'(z)=-z\varphi(z)$, and the identity rests on this equation.

**Assumption A1.** $g\colon\mathbb{R}\to\mathbb{R}$ is absolutely continuous on every bounded interval, that is, $g(x)=g(0)+\int_0^xg'(y)\,\mathrm{d}y$ for all $x$ with $g'$ integrable on bounded intervals, and $\mathbb{E}|g'(Z)|<\infty$.

The identity is often stated for smooth $g$, or with the extra conditions $g(z)\varphi(z)\to0$ as $|z|\to\infty$ and $\mathbb{E}|Zg(Z)|<\infty$. Smoothness is stronger than needed: A1 allows kinks and unbounded derivatives. The two extra conditions are redundant, because A1 implies both (Remark 1 and the theorem). Since $\mathbb{E}|g'(Z)|<\infty$ only says that $\mathbb{E}[g'(Z)]$ is a finite expectation, nothing is assumed beyond absolute continuity and a meaningful right-hand side. Absolute continuity itself cannot be dropped (see the worked example).

## Result

**Theorem (Stein, 1981, 1986).**

(i) If $Z\sim\mathcal{N}(0,1)$ and $g$ satisfies A1, then $\mathbb{E}|Zg(Z)|<\infty$ and

$$
\mathbb{E}[Zg(Z)]=\mathbb{E}[g'(Z)]. \qquad (1)
$$

(ii) If $W$ is a random variable such that, for every $g\in C_b^1$, $Wg(W)$ is integrable and

$$
\mathbb{E}[Wg(W)]=\mathbb{E}[g'(W)], \qquad (2)
$$

then $W\sim\mathcal{N}(0,1)$.

**Remark 1.** Under A1 the boundary term of the integration by parts vanishes by itself: $g(z)\varphi(z)\to0$ as $|z|\to\infty$. For $z>0$,

$$
|g(z)-g(0)|\,\varphi(z)\le\int_0^{\infty}|g'(y)|\,\varphi(y)\,\mathbf{1}\{y<z\}\,\frac{\varphi(z)}{\varphi(y)}\,\mathrm{d}y .
$$

For $0\le y<z$ the ratio is at most $1$, and for fixed $y$ it tends to $0$ as $z\to\infty$. The integrand is therefore dominated by the integrable function $|g'|\varphi$ and tends to $0$ pointwise, so the integral tends to $0$ by dominated convergence. The case $z<0$ is the same.

**Remark 2.** Part (ii) does not need $\mathbb{E}|W|<\infty$ as a separate assumption. The function $\arctan$ is in $C_b^1$ and $|w|\le1+\tfrac4\pi\,w\arctan w$ for all $w$, since $\arctan|w|\ge\pi/4$ for $|w|\ge1$. As $W\arctan W$ is integrable by hypothesis, $\mathbb{E}|W|<\infty$.

## Proof

Part (i) writes $g$ as the integral of $g'$ and exchanges the order of integration. Part (ii) solves a first-order differential equation, whose solution turns (2) into $\mathbb{E}h(W)=\mathbb{E}h(Z)$.

**Lemma 1.** For every $y\in\mathbb{R}$,

$$
\int_y^\infty z\varphi(z)\,\mathrm{d}z=\varphi(y)=-\int_{-\infty}^yz\varphi(z)\,\mathrm{d}z , \qquad (3)
$$

and for every $y\ge0$,

$$
1-\Phi(y)\le\sqrt{\pi/2}\;\varphi(y)\qquad\text{and}\qquad y\,\big(1-\Phi(y)\big)\le\varphi(y). \qquad (4)
$$

*Proof.* Since $\varphi'(z)=-z\varphi(z)$ and $\varphi(z)\to0$ as $|z|\to\infty$, integrating $-\varphi'$ over $(y,\infty)$ and $(-\infty,y)$ gives (3). For $y\ge0$, the substitution $z=y+t$ and $\varphi(y+t)=\varphi(y)\,e^{-yt-t^2/2}$ give

$$
\frac{1-\Phi(y)}{\varphi(y)}=\int_0^\infty e^{-yt-t^2/2}\,\mathrm{d}t .
$$

Since $e^{-yt}\le1$, the right side is at most $\int_0^\infty e^{-t^2/2}\,\mathrm{d}t=\sqrt{\pi/2}$. Since $e^{-t^2/2}\le1$, it is also at most $\int_0^\infty e^{-yt}\,\mathrm{d}t=1/y$ for $y>0$; for $y=0$ the second bound in (4) is trivial. ∎

**Lemma 2.** Let $h\in C_b$ and $c=\|h-Nh\|$. The function

$$
f_h(w)=\frac1{\varphi(w)}\int_{-\infty}^w\big(h(x)-Nh\big)\varphi(x)\,\mathrm{d}x \qquad (5)
$$

is in $C_b^1$, with $\|f_h\|\le c\sqrt{\pi/2}$ and $\|f_h'\|\le2c$, and it solves

$$
f_h'(w)-w\,f_h(w)=h(w)-Nh\qquad(w\in\mathbb{R}). \qquad (6)
$$

*Proof.* **Step 1: the equation.** The integrand in (5) is continuous, so the integral is continuously differentiable in $w$ with derivative $(h(w)-Nh)\varphi(w)$. Since $(1/\varphi)'=-\varphi'/\varphi^2=w/\varphi$, the product rule gives $f_h'(w)=w\,f_h(w)+h(w)-Nh$, which is (6) and shows that $f_h'$ is continuous.

**Step 2: bounds.** For $w\le0$, bounding $|h-Nh|$ by $c$ in (5) gives $|f_h(w)|\le c\,\Phi(w)/\varphi(w)$. For $w\ge0$, note that $\int_{\mathbb{R}}(h-Nh)\varphi\,\mathrm{d}x=Nh-Nh=0$, so $f_h(w)=-\frac1{\varphi(w)}\int_w^\infty(h(x)-Nh)\varphi(x)\,\mathrm{d}x$ and $|f_h(w)|\le c\,(1-\Phi(w))/\varphi(w)$. As $\Phi(w)=1-\Phi(|w|)$ for $w\le0$ and $\varphi$ is even, in both cases

$$
|f_h(w)|\le c\,\frac{1-\Phi(|w|)}{\varphi(|w|)} .
$$

By (4), $|f_h(w)|\le c\sqrt{\pi/2}$ and $|w\,f_h(w)|\le c$. Then (6) gives $|f_h'(w)|\le|w\,f_h(w)|+|h(w)-Nh|\le2c$. ∎

*Proof of the theorem.* **Step 1: reduction to $g(0)=0$.** Since $\mathbb{E}|Z|<\infty$ and $\mathbb{E}Z=0$, replacing $g$ by $g-g(0)$ changes neither side of (1) nor the integrability of $Zg(Z)$. So let $g(0)=0$.

**Step 2: the positive half-line.** For $z>0$, $g(z)=\int_0^zg'(y)\,\mathrm{d}y$. Exchanging the integrals and using (3),

$$
\begin{aligned}
\int_0^\infty z\,g(z)\varphi(z)\,\mathrm{d}z&=\int_0^\infty\Big(\int_0^zg'(y)\,\mathrm{d}y\Big)z\varphi(z)\,\mathrm{d}z\\
&=\int_0^\infty g'(y)\Big(\int_y^\infty z\varphi(z)\,\mathrm{d}z\Big)\,\mathrm{d}y=\int_0^\infty g'(y)\varphi(y)\,\mathrm{d}y .
\end{aligned}
$$

**Step 3: the negative half-line.** For $z<0$, $g(z)=-\int_z^0g'(y)\,\mathrm{d}y$. In the same way,

$$
\int_{-\infty}^0z\,g(z)\varphi(z)\,\mathrm{d}z=\int_{-\infty}^0g'(y)\Big(-\int_{-\infty}^yz\varphi(z)\,\mathrm{d}z\Big)\,\mathrm{d}y=\int_{-\infty}^0g'(y)\varphi(y)\,\mathrm{d}y .
$$

*Justification (Fubini–Tonelli).* Take a Borel version of $g'$. On $\{0<y<z\}$ and on $\{z<y<0\}$ the integrand $g'(y)\,z\varphi(z)$ is jointly measurable. By Tonelli’s theorem and (3), the integral of $|g'(y)|\,|z|\varphi(z)$ over the two regions together is $\int_{\mathbb{R}}|g'(y)|\varphi(y)\,\mathrm{d}y=\mathbb{E}|g'(Z)|<\infty$. Fubini’s theorem therefore applies to both exchanges. Since $|g(z)|\le\big|\int_0^z|g'(y)|\,\mathrm{d}y\big|$, the same computation gives $\mathbb{E}|Zg(Z)|\le\mathbb{E}|g'(Z)|<\infty$ when $g(0)=0$.

**Step 4: conclusion of (i).** Adding the two half-lines gives $\mathbb{E}[Zg(Z)]=\int_{\mathbb{R}}g'(y)\varphi(y)\,\mathrm{d}y=\mathbb{E}[g'(Z)]$.

**Step 5: proof of (ii).** Let $h\in C_b$ and let $f_h\in C_b^1$ be the solution in Lemma 2. Put $w=W$ in (6) and take expectations; $h(W)$ and $f_h'(W)$ are bounded, and $Wf_h(W)$ is integrable by hypothesis. By (2) with $g=f_h$,

$$
\mathbb{E}h(W)-\mathbb{E}h(Z)=\mathbb{E}[f_h'(W)]-\mathbb{E}[Wf_h(W)]=-D_{f_h}(W)=0 . \qquad (7)
$$

So $\mathbb{E}h(W)=\mathbb{E}h(Z)$ for every bounded continuous $h$. Such expectations determine the law of a random variable, hence $W\sim\mathcal{N}(0,1)$. ∎

**Alternative route to (ii).** Sines and cosines are enough. Suppose $\mathbb{E}|W|<\infty$ and (2) holds for $g(w)=\cos(uw)$ and $g(w)=\sin(uw)$, for every $u>0$. Combining the two, $\mathbb{E}[We^{iuW}]=iu\,\psi(u)$ with $\psi(u)=\mathbb{E}e^{iuW}$. Because $|We^{iuW}|\le|W|$, dominated convergence allows differentiation under the expectation: $\psi'(u)=i\,\mathbb{E}[We^{iuW}]=-u\,\psi(u)$. Solving this equation with $\psi(0)=1$ gives $\psi(u)=e^{-u^2/2}$ for $u\ge0$, and complex conjugation extends it to $u<0$. This is the characteristic function of $\mathcal{N}(0,1)$.

## Insights

1. **Multiplying by $Z$ differentiates.** Averaged against the Gaussian, multiplication by $Z$ does the work of a derivative. If $z\mapsto g(x+\sigma z)$ satisfies A1 for some $\sigma>0$, then (1) applied to it gives $\mathbb{E}[g'(x+\sigma Z)]=\sigma^{-1}\mathbb{E}[Zg(x+\sigma Z)]$: the average slope of $g$ around $x$ is computed from values of $g$ alone.
2. **Each $g$ is a test, and only the Gaussian passes them all.** Each $g$ gives one equation that the law of $W$ must satisfy: $g\equiv1$ asks for $\mathbb{E}W=0$, and the unbounded $g(w)=w$ asks for $\mathbb{E}W^2=1$. By part (ii) no other distribution passes every test in $C_b^1$, and by the alternative route the tests $\cos(uw)$ and $\sin(uw)$ already suffice.
3. **The defect is the error of a Gaussian approximation.** The first two equalities in (7) hold for every $W$ with $\mathbb{E}|W|<\infty$. They write the error $\mathbb{E}h(W)-\mathbb{E}h(Z)$ of replacing $W$ by $Z$ as an expectation over $W$ alone. This formula is the starting point of the error bounds of Stein (1972).
4. **The multiplier is the score.** If $X$ has a positive continuously differentiable density $p$ with score $\rho=(\log p)'$, and $g$ is continuously differentiable and vanishes outside a bounded interval, then $\int(gp)'\,\mathrm{d}x=0$ gives $\mathbb{E}[g'(X)]=-\mathbb{E}[\rho(X)g(X)]$. For the Gaussian, $\rho(z)=-z$ and this is (1). The score does not involve the normalising constant of $p$, so such identities can test the fit of unnormalised models (Liu, Lee and Jordan, 2016).

> **Averaged against a Gaussian, multiplying by $Z$ is differentiation, and only a Gaussian makes it so.** (pull quote)

## Uses and consequences

Each result below is part (i) of the theorem applied to a well-chosen $g$.

### The multivariate identity

**Corollary 1.** Let $X\sim\mathcal{N}(\mu,\Sigma)$ in $\mathbb{R}^d$, with $\Sigma$ possibly singular, and let $g\colon\mathbb{R}^d\to\mathbb{R}$ be continuously differentiable with $\mathbb{E}\|\nabla g(X)\|<\infty$. Then $\mathbb{E}\big[\|X-\mu\|\,|g(X)|\big]<\infty$ and

$$
\mathbb{E}[(X-\mu)\,g(X)]=\Sigma\,\mathbb{E}[\nabla g(X)] . \qquad (8)
$$

*Proof.* **Step 1: standard case, one coordinate.** Let $X=Z=(Z_1,\dots,Z_d)$ have independent $\mathcal{N}(0,1)$ coordinates and let $Z'$ be an independent copy. Fix $j$ and let $Z^{(j)}$ be $Z$ with $Z_j$ replaced by $Z_j'$. By Tonelli’s theorem, for almost every value of the other coordinates, $k(z)=g(\dots,Z_{j-1},z,Z_{j+1},\dots)$ satisfies A1. The proof of the theorem gives $\mathbb{E}|Z_j(k(Z_j)-k(0))|\le\mathbb{E}|k'(Z_j)|$. The same exchange of integrals without the factor $|z|$, followed by (4), gives

$$
\mathbb{E}|k(Z_j)-k(0)|\le\int_{\mathbb{R}}|k'(y)|\big(1-\Phi(|y|)\big)\,\mathrm{d}y\le\sqrt{\pi/2}\;\mathbb{E}|k'(Z_j)| .
$$

Write $k(Z_j)-k(Z_j')=(k(Z_j)-k(0))-(k(Z_j')-k(0))$ and use $\mathbb{E}|Z_j|=\sqrt{2/\pi}$ and independence. Averaging over the other coordinates,

$$
\mathbb{E}|g(Z)-g(Z^{(j)})|\le\sqrt{2\pi}\,\mathbb{E}|\partial_jg(Z)|,\qquad
\mathbb{E}\big[|Z_j|\,|g(Z)-g(Z^{(j)})|\big]\le2\,\mathbb{E}|\partial_jg(Z)| .
$$

**Step 2: standard case, integrability.** Pass from $Z$ to $Z'$ by replacing one coordinate at a time. Each intermediate vector is standard Gaussian, so the first bound, applied $d$ times, gives $\mathbb{E}|g(Z)-g(Z')|\le\sqrt{2\pi}\sum_j\mathbb{E}|\partial_jg(Z)|<\infty$. By Fubini’s theorem $\mathbb{E}|g(Z)-g(z')|<\infty$ for some fixed $z'$, so $\mathbb{E}|g(Z)|<\infty$. Since $Z_j$ is independent of $Z^{(j)}$, which has the law of $Z$, the second bound gives $\mathbb{E}[|Z_j|\,|g(Z)|]\le2\,\mathbb{E}|\partial_jg(Z)|+\mathbb{E}|Z_j|\,\mathbb{E}|g(Z)|<\infty$.

**Step 3: standard case, identity.** By the theorem, $\mathbb{E}[Z_jk(Z_j)]=\mathbb{E}[k'(Z_j)]$ for almost every value of the other coordinates. Averaging over them, which Fubini’s theorem allows by the integrability just shown, gives $\mathbb{E}[Z_jg(Z)]=\mathbb{E}[\partial_jg(Z)]$.

**Step 4: general case.** Write $\Sigma=AA^{\mathsf T}$ with $A$ square, so that $X$ has the law of $\mu+AZ$. The function $G(z)=g(\mu+Az)$ is continuously differentiable with $\nabla G(z)=A^{\mathsf T}\nabla g(\mu+Az)$, so $\mathbb{E}\|\nabla G(Z)\|\le\|A\|\,\mathbb{E}\|\nabla g(X)\|<\infty$. By the standard case, $\mathbb{E}[\|AZ\|\,|G(Z)|]<\infty$ and $\mathbb{E}[(X-\mu)g(X)]=A\,\mathbb{E}[Z\,G(Z)]=A\,\mathbb{E}[\nabla G(Z)]=AA^{\mathsf T}\,\mathbb{E}[\nabla g(X)]$. ∎

For $Y\sim\mathcal{N}(\theta,\sigma^2I_d)$ and $g=(g_1,\dots,g_d)$ with each $g_j$ as in Corollary 1, applying (8) to each $g_j$ and summing gives $\mathbb{E}[(Y-\theta)^{\mathsf T}g(Y)]=\sigma^2\,\mathbb{E}[\sum_j\partial_jg_j(Y)]$. The integrand on the right does not contain the unknown mean $\theta$, and this is what lets Stein (1981) estimate the risk of an estimator from $Y$ alone when $\sigma^2$ is known. The result is Stein’s unbiased risk estimate, the subject of No. 03. If $\theta$ is itself random, writing the right-hand side through the score of the marginal density of $Y$, as in the fourth insight, gives Tweedie’s formula for $\mathbb{E}[\theta\mid Y]$, the subject of No. 04.

### Gaussian moments

**Corollary 2.** $\mathbb{E}Z^{n+1}=n\,\mathbb{E}Z^{n-1}$ for every integer $n\ge1$. Hence $\mathbb{E}Z^{2k-1}=0$ and $\mathbb{E}Z^{2k}=(2k-1)!!=1\cdot3\cdots(2k-1)$ for $k\ge1$.

*Proof.* $g(z)=z^n$ satisfies A1, because $Z$ has moments of all orders; (1) is the recursion. Starting from $\mathbb{E}Z=0$ and $\mathbb{E}Z^0=1$, induction gives both formulas. ∎

### A variance bound

**Corollary 3** (Chernoff, 1981)**.** Let $g$ be absolutely continuous on every bounded interval with $\mathbb{E}[g'(Z)^2]<\infty$. Then $\mathbb{E}[g(Z)^2]<\infty$ and

$$
\operatorname{Var}g(Z)\le\mathbb{E}[g'(Z)^2], \qquad (9)
$$

with equality if and only if $g(z)=\alpha+\beta z$ for constants $\alpha,\beta$.

*Proof.* The argument is that of Cacoullos (1982), with the theorem supplying the last step.

**Step 1: the bound.** Let $G(z)=\int_0^zg'(y)^2\,\mathrm{d}y$. Then $G'=(g')^2$ almost everywhere and $\mathbb{E}|G'(Z)|=\mathbb{E}[g'(Z)^2]<\infty$, so $G$ satisfies A1. By the Cauchy–Schwarz inequality on the interval between $0$ and $z$,

$$
\big(g(z)-g(0)\big)^2=\Big(\int_0^zg'(y)\,\mathrm{d}y\Big)^2\le|z|\,|G(z)|=z\,G(z), \qquad (10)
$$

since $z$ and $G(z)$ have the same sign. Taking expectations and applying (1) to $G$,

$$
\operatorname{Var}g(Z)\le\mathbb{E}\big(g(Z)-g(0)\big)^2\le\mathbb{E}[Z\,G(Z)]=\mathbb{E}[G'(Z)]=\mathbb{E}[g'(Z)^2] .
$$

**Step 2: equality.** Suppose that equality holds. The difference of the two sides of (10) is continuous, non-negative and has mean $0$ under a positive density, so it vanishes for every $z$. Equality in Cauchy–Schwarz on $[0,z]$ for every $z>0$ makes $g'$ equal to a constant $\beta_+$ almost everywhere on $(0,\infty)$; likewise $g'=\beta_-$ almost everywhere on $(-\infty,0)$. The first inequality in the last display is then also an equality, so $\mathbb{E}g(Z)=g(0)$. But $\mathbb{E}g(Z)-g(0)=\beta_+\mathbb{E}[Z\mathbf{1}\{Z>0\}]+\beta_-\mathbb{E}[Z\mathbf{1}\{Z<0\}]=(\beta_+-\beta_-)\varphi(0)$ by (3), so $\beta_+=\beta_-$. Conversely, for $g(z)=\alpha+\beta z$ both sides of (9) equal $\beta^2$. ∎

## Worked example

**A jump breaks the identity.** Let $g(z)=\mathbf{1}\{z>0\}$. Its derivative is $0$ except at $z=0$, where it does not exist, so $\mathbb{E}[g'(Z)]=0$, but $\mathbb{E}[Zg(Z)]=\int_0^\infty z\varphi(z)\,\mathrm{d}z=\varphi(0)\approx0.3989$ by (3). The integral of $g'$ does not recover $g$, and the missing mass is the jump times the density at the jump. Differentiability almost everywhere is therefore not enough.

**A family approaching the Gaussian.** Let $\varepsilon=\pm1$ with probability $\tfrac12$ each, independent of $Z$, and for $0\le a\le1$ let

$$
W_a=a\,\varepsilon+s\,Z,\qquad s=\sqrt{1-a^2} .
$$

Then $W_0=Z$ is Gaussian and $W_1=\varepsilon$ is a random sign. Every $W_a$ has mean $0$ and variance $a^2+s^2=1$, so all of them pass the tests $g\equiv1$ and $g(w)=w$.

**The defect in closed form.** Let $g\in C_b^1$. Given $\varepsilon$, (1) applied to $z\mapsto g(a\varepsilon+sz)$ gives $\mathbb{E}[Zg(W_a)]=s\,\mathbb{E}[g'(W_a)]$. Hence $\mathbb{E}[W_ag(W_a)]=a\,\mathbb{E}[\varepsilon g(W_a)]+s^2\,\mathbb{E}[g'(W_a)]$, and since $s^2-1=-a^2$,

$$
D_g(W_a)=a\,\mathbb{E}[\varepsilon g(W_a)]-a^2\,\mathbb{E}[g'(W_a)] .
$$

Take $g(w)=\sin(uw)/u$ with frequency $u>0$, and write $D_a(u)$ for the defect of $W_a$ at this $g$. Dividing by $u$ keeps $|g'|\le1$, so frequencies can be compared. From $\mathbb{E}e^{iusZ}=e^{-s^2u^2/2}$ and the addition formulas, $\mathbb{E}[\varepsilon\sin(uW_a)]=\sin(au)\,e^{-s^2u^2/2}$ and $\mathbb{E}[\cos(uW_a)]=\cos(au)\,e^{-s^2u^2/2}$. Therefore

$$
\begin{aligned}
D_a(u)&=\tfrac1u\,\mathbb{E}[W_a\sin(uW_a)]-\mathbb{E}[\cos(uW_a)]\\
&=\tfrac au\,e^{-(1-a^2)u^2/2}\big(\sin(au)-au\cos(au)\big).
\end{aligned} \qquad (11)
$$

**Reading the formula.** Since $\sin x-x\cos x=\int_0^xt\sin t\,\mathrm{d}t$, the defect is strictly positive for $0<u<\pi/a$ when $a>0$: every non-Gaussian member of the family is detected. The same integral and $|\sin t|\le t$ give $|D_a(u)|\le a^4u^2/3$, so at each frequency the defect vanishes at least as fast as $a^4$ when $a\to0$. For fixed $a<1$ the exponential factor removes it at high frequencies; for $a=1$ there is no such factor and the defect keeps oscillating. The figure shows $D_a(u)$, and at $u=2$ the two sides of (2) and their difference are as follows.

1. $a=1$: $\tfrac12\mathbb{E}[W_a\sin(2W_a)]=0.4546$, $\mathbb{E}[\cos(2W_a)]=-0.4161$, $D_a(2)=0.8708$;
2. $a=0.9$: $\tfrac12\mathbb{E}[W_a\sin(2W_a)]=0.2702$, $\mathbb{E}[\cos(2W_a)]=-0.1554$, $D_a(2)=0.4255$;
3. $a=0.8$: $\tfrac12\mathbb{E}[W_a\sin(2W_a)]=0.1895$, $\mathbb{E}[\cos(2W_a)]=-0.0142$, $D_a(2)=0.2037$;
4. $a=0.5$: $\tfrac12\mathbb{E}[W_a\sin(2W_a)]=0.1374$, $\mathbb{E}[\cos(2W_a)]=0.1206$, $D_a(2)=0.0168$;
5. $a=0$: $\tfrac12\mathbb{E}[W_a\sin(2W_a)]=0.1353$, $\mathbb{E}[\cos(2W_a)]=0.1353$, $D_a(2)=0.0000$.

![Defect Dₐ(u) of Wₐ = aε + √(1 − a²) Z at the test function sin(uw)/u, from (11), for the values of a marked on the grey bar. Every Wₐ has mean 0 and variance 1. Only the Gaussian, a = 0, has zero defect at every u.](stein-figure.png)

*Defect Dₐ(u) of Wₐ = aε + √(1 − a²) Z at the test function sin(uw)/u, from (11), for the values of a marked on the grey bar. Every Wₐ has mean 0 and variance 1. Only the Gaussian, a = 0, has zero defect at every u.*

## Numerical check

Row 1 uses exact rational moments from the series of $\mathbb{E}e^{tZ}=e^{t^2/2}$, row 6 a Gauss–Hermite rule that is exact for this polynomial, and row 9 a finite difference of the computed $f_h$; the others use adaptive quadrature. A pair gives the left and right sides.

1. $g(z)=z^7$: both sides. Exact $105$; numerical $105$, $105$.
2. $g(z)=\max(z-1,0)$: $\mathbb{E}[Zg(Z)]$. Exact $0.158655$; numerical $0.158655$.
3. $g(z)=\operatorname{sign}(z)|z|^{1/2}$: both sides. Exact $0.860040$; numerical $0.860040$, $0.860040$.
4. $g(z)=ze^{z^2/4}$: both sides. Exact $2.828427$; numerical $2.828427$, $2.828427$.
5. $g(z)=\mathbf{1}\{z>0\}$: $\mathbb{E}[Zg(Z)]$. Exact $0.398942$; numerical $0.398942$.
6. $g(x)=x_1x_2^2$: both sides of (8). Exact $(8,4)$; numerical $(8,4)$, $(8,4)$.
7. $g=\sin$: $\operatorname{Var}g(Z)$. Exact $0.432332$; numerical $0.432332$.
8. $g=\sin$: $\mathbb{E}[g'(Z)^2]$. Exact $0.567668$; numerical $0.567668$.
9. $h=\cos$, $W_{4/5}$: first equality in (7). Exact $-0.024592$; numerical $-0.024592$, $-0.024592$.

Rows 2–4 test a kink, an unbounded derivative and fast growth; the exact values are $1-\Phi(1)$, $2^{3/4}\Gamma(\tfrac54)/\sqrt\pi$ (substitute $t=z^2/2$ in $\mathbb{E}|Z|^{3/2}$) and $2\sqrt2$ (as $e^{z^2/4}\varphi(z)$ is $\sqrt2$ times the $\mathcal{N}(0,2)$ density). Row 5 is the jump: $\varphi(0)$, against $\mathbb{E}[g'(Z)]=0$. In row 6, $\mu=(1,-1)$, $\Sigma$ has rows $(2,1)$ and $(1,3)$, and $\mathbb{E}[\nabla g(X)]=(4,0)$. Rows 7 and 8 are $\tfrac12(1\mp e^{-2})$. In row 9, $\mathbb{E}h(W_a)-\mathbb{E}h(Z)=\cos(a)\,e^{-(1-a^2)/2}-e^{-1/2}$.

**Code.** Every number above is printed by the script below (Python 3, NumPy, SciPy); its docstring gives the requirements.

```python
"""The Quiet Theorems No. 02: numerical check.

Prints every number in the PDF's tables.
Requires Python >= 3.8, NumPy >= 1.20 and
SciPy >= 1.6.
Tested with Python 3.13, NumPy 2.5, SciPy 1.18.
Run: python3 check.py
"""
from fractions import Fraction
from math import erfc, factorial, gamma, pi, sqrt

import numpy as np
from scipy.integrate import quad

def phi(z):
    return np.exp(-z * z / 2) / sqrt(2 * pi)

def E(f, pts=(0,), L=40.0):
    """E f(Z), adaptive quadrature split at pts."""
    e = [-L, *pts, L]
    return sum(quad(lambda z: f(z) * phi(z), a, b,
                    limit=400, epsabs=1e-13,
                    epsrel=1e-12)[0]
               for a, b in zip(e, e[1:]))

# 1. Polynomial g(z) = z^7, exact rationals. Moments
#    from the series of E exp(tZ) = exp(t^2/2).
def m(n):          # E Z^n
    if n % 2:
        return Fraction(0)
    k = n // 2
    return Fraction(factorial(n), 2**k * factorial(k))

print(f"z^7:  E Zg = {m(8)}, E g' = {7 * m(6)}")

# 2. Kink: g(z) = max(z - 1, 0), E g' = P(Z > 1).
a = E(lambda z: z * max(z - 1, 0), pts=(1,))
print(f"kink: E Zg = {a:.6f},"
      f" exact {erfc(1 / sqrt(2)) / 2:.6f}")

# 3. Unbounded g': g(z) = sign(z) |z|^(1/2).
#    The substitution |z| = s^2 removes the
#    singularity of g' at 0.
a = E(lambda z: abs(z) ** 1.5)
b = 2 * quad(lambda s: phi(s * s), 0, 7,
             epsabs=1e-13)[0]
c = 2**0.75 * gamma(1.25) / sqrt(pi)
print(f"root: E Zg = {a:.6f}, E g' = {b:.6f},"
      f" exact {c:.6f}")

# 4. Fast growth: g(z) = z exp(z^2/4).
a = E(lambda z: z * z * np.exp(z * z / 4))
b = E(lambda z: (1 + z * z / 2) * np.exp(z * z / 4))
print(f"grow: E Zg = {a:.6f}, E g' = {b:.6f},"
      f" exact {2 * sqrt(2):.6f}")

# 5. Jump: g(z) = 1{z > 0}; g' = 0 almost everywhere.
a = E(lambda z: z * (z > 0))
print(f"jump: E Zg = {a:.6f},"
      f" phi(0) = {phi(0):.6f}, E g' = 0")

# 6. Two dimensions: X ~ N(mu, S), g = x1 x2^2.
#    Gauss-Hermite with 8 nodes, exact for this g.
S = np.array([[2.0, 1.0], [1.0, 3.0]])
mu = np.array([1.0, -1.0])
A = np.linalg.cholesky(S)
x, w = np.polynomial.hermite_e.hermegauss(8)
w = w / w.sum()
lhs, grad = np.zeros(2), np.zeros(2)
for i in range(8):
    for j in range(8):
        X = mu + A @ np.array([x[i], x[j]])
        p = w[i] * w[j]
        lhs += p * (X - mu) * X[0] * X[1] ** 2
        grad += p * np.array([X[1] ** 2,
                              2 * X[0] * X[1]])
rhs = S @ grad
print(f"2-d:  E(X-mu)g = ({lhs[0]:.6f},"
      f" {lhs[1]:.6f}), S E grad g ="
      f" ({rhs[0]:.6f}, {rhs[1]:.6f})")

# 7. Variance bound for g = sin.
v = E(lambda z: np.sin(z) ** 2) - E(np.sin) ** 2
d = E(lambda z: np.cos(z) ** 2)
print(f"sin:  Var = {v:.6f}, exact"
      f" {(1 - np.exp(-2)) / 2:.6f}")
print(f"sin:  E g'^2 = {d:.6f}, exact"
      f" {(1 + np.exp(-2)) / 2:.6f}")

# 8. Defect of W = a eps + sqrt(1 - a^2) Z for
#    g(w) = sin(u w)/u: closed form, quadrature.
def Dexact(a, u):
    return (a / u * np.exp(-(1 - a*a) * u*u / 2)
            * (np.sin(a * u) - a * u * np.cos(a * u)))

def EW(f, a):      # E f(W)
    s = sqrt(1 - a * a)
    return sum(E(lambda z: f(e * a + s * z)) / 2
               for e in (-1, 1))

u = 2.0
for a in (1.0, 0.9, 0.8, 0.5, 0.0):
    l = EW(lambda w: w * np.sin(u * w) / u, a)
    r = EW(lambda w: np.cos(u * w), a)
    d = round(l - r, 4) + 0.0
    print(f"a = {a:4.2f}: {l:7.4f} {r:7.4f}"
          f" {d:7.4f}  exact {Dexact(a, u):7.4f}")

# 9. Stein equation: E h(W) - E h(Z) = E[f'(W) -
#    W f(W)] for h = cos, a = 4/5.
Nh = np.exp(-0.5)

def f(w):          # solution, by its tail integral
    t = -abs(w)    # h even, so f is odd
    I = quad(lambda s: (np.cos(t - s) - Nh)
             * np.exp(t * s - s * s / 2), 0, 40,
             epsabs=1e-13, limit=400)[0]
    return I if w <= 0 else -I

a, H = 0.8, 1e-3
def df(w):         # f', 4-point difference
    return (f(w - 2 * H) - 8 * f(w - H)
            + 8 * f(w + H) - f(w + 2 * H)) / (12 * H)

x, w = np.polynomial.hermite_e.hermegauss(40)
w = w / w.sum()
s = sqrt(1 - a * a)
r = sum(p * (df(y) - y * f(y)) / 2
        for z, p in zip(x, w)
        for y in (a + s * z, -a + s * z))
l = np.cos(a) * np.exp(-s * s / 2) - Nh
print(f"E h(W) - E h(Z)   = {l:.6f}")
print(f"E[f'(W) - W f(W)] = {r:.6f}")
```

**Output:**

```
z^7:  E Zg = 105, E g' = 105
kink: E Zg = 0.158655, exact 0.158655
root: E Zg = 0.860040, E g' = 0.860040, exact 0.860040
grow: E Zg = 2.828427, E g' = 2.828427, exact 2.828427
jump: E Zg = 0.398942, phi(0) = 0.398942, E g' = 0
2-d:  E(X-mu)g = (8.000000, 4.000000), S E grad g = (8.000000, 4.000000)
sin:  Var = 0.432332, exact 0.432332
sin:  E g'^2 = 0.567668, exact 0.567668
a = 1.00:  0.4546 -0.4161  0.8708  exact  0.8708
a = 0.90:  0.2702 -0.1554  0.4255  exact  0.4255
a = 0.80:  0.1895 -0.0142  0.2037  exact  0.2037
a = 0.50:  0.1374  0.1206  0.0168  exact  0.0168
a = 0.00:  0.1353  0.1353  0.0000  exact  0.0000
E h(W) - E h(Z)   = -0.024592
E[f'(W) - W f(W)] = -0.024592
```

## Notes

The identity is Lemma 1 of Charles Stein’s *Estimation of the mean of a multivariate normal distribution* (Stein, 1981). There $g$ is an indefinite integral of a measurable function $g'$ with $\mathbb{E}|g'(Z)|<\infty$, which is A1, and the identity leads to an unbiased estimate of the risk of an arbitrary estimator of a Gaussian mean. The converse has an earlier root. Stein’s *A bound for the error in the normal approximation to the distribution of a sum of dependent random variables* (Stein, 1972; equations (2.12) and (2.13)) contains the differential equation (6) and the first equality in (7), and uses them to bound the error of a normal approximation. The converse is implicit there and is stated explicitly in his monograph *Approximate Computation of Expectations* (Stein, 1986; p. 21).

### References

Cacoullos, T. (1982). On upper and lower bounds for the variance of a function of a random variable. *The Annals of Probability*, 10(3), 799–809.

Chernoff, H. (1981). A note on an inequality involving the normal distribution. *The Annals of Probability*, 9(3), 533–535.

Liu, Q., Lee, J. D. and Jordan, M. I. (2016). A kernelized Stein discrepancy for goodness-of-fit tests. *Proceedings of the 33rd International Conference on Machine Learning*, 48, 276–284.

Stein, C. (1972). A bound for the error in the normal approximation to the distribution of a sum of dependent random variables. *Proceedings of the Sixth Berkeley Symposium on Mathematical Statistics and Probability*, 2, 583–602.

Stein, C. (1986). *Approximate Computation of Expectations*. Institute of Mathematical Statistics, Hayward, CA.

Stein, C. M. (1981). Estimation of the mean of a multivariate normal distribution. *The Annals of Statistics*, 9(6), 1135–1151.
