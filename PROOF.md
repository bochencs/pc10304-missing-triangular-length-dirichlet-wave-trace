# A missing triangular length in the Dirichlet wave trace

**Theorem.** There is a bounded planar domain with $C^\infty$ boundary of strictly positive curvature for which $L=3\sqrt 3$ is an isolated billiard length and the Dirichlet wave trace is $C^\infty$ on a neighborhood of $L$. Exactly four geometric closed rays have this length. All four are primitive nondegenerate equilateral triangles. The perimeter exceeds $L$.

Here the trace is the distribution $w(t)=\sum_k\cos(t\lambda_k)$, with $\lambda_k^2$ the eigenvalues of the positive Dirichlet Laplacian, counted with multiplicity.

Koval and Vig [KV, Theorem 1.1 and §2.3] construct tables attaining each prescribed finite order of regularity. Their tables can be arbitrarily close to an ellipse in the smooth topology. We use the freedom to prescribe substantially different curvatures on four triangles of **the same period**. This gives the four phases already at order zero. At every later order, a shape derivative at just two impacts suffices. This yields a single smooth table for all orders.

The curvature variation is important. For a sufficiently small $C^8$ perturbation of the disk, [HZ22, Theorem 1.4] gives a singularity at every length with winding one. Our construction permits $C^1$ proximity to the unit circle but prescribes curvature $1/8$ at some contacts. The two additional signatures below come from critical configurations with at least two positive Hessian eigenvalues, outside the near-degenerate splitting in [KV, §4].

In a different setting, Nifa [N, Theorem 1.1] reports missing periods for closed locally symmetric nine-manifolds. We treat the scalar Dirichlet problem on a planar region with reflecting boundary.

## 1. The four critical configurations

Write $e(\theta)=(\cos\theta,\sin\theta)$ and use a radial boundary $X(\theta)=R(\theta)e(\theta)$ about the origin. For $r=0,1,2,3$, mark the three angles
\[
 \theta_{r,k}=2\pi r\sqrt 2/100+2\pi(k-1)/3,\qquad k=1,2,3 .
\]
At the twelve marks prescribe $R=1$, $R'=0$. Thus the normals are radial and each triple forms a reflected ray $T_r$ of length $L$. A closed ray using only marks obeys the reflection law of the unit circle. Its successive angles advance by a fixed rational multiple of $2\pi$, since it is closed. Marks in different triples differ by an irrational multiple of $2\pi$. Hence a marked-only ray is one of these triangles or an iterate.

Write $d_{ij}=|X(s_i)-X(s_j)|$ in local arclength coordinates and let $H$ be the Hessian of $F=d_{12}+d_{23}+d_{31}$ at an ordered triangle. The incidence cosine relative to the normal is $\gamma=\sqrt 3/2$, the link length is $d=\sqrt 3$ and $b=\gamma^2/d=\sqrt 3/4$. Differentiating the distance gives the mixed derivative $b$ on each link and the pure derivative $b-\gamma\kappa_i$ at its $i$th endpoint. Indeed, the two tangents have opposite signed components of magnitude $\gamma$ normal to the chord. The curvature acceleration points inward. Thus
\[
 H=bM,\qquad M=\mathbf 1\mathbf 1^t+\operatorname{diag}(x,x,z),
 \qquad (x,x,z)=(1-4\kappa_1,1-4\kappa_2,1-4\kappa_3).
\]
Here $\mathbf 1=(1,1,1)^t$. At each mark arclength and angle have derivative one with respect to each other. The critical Hessian therefore agrees in these two systems.

Choose the following positive curvatures through the entries $x,z$.

| $r$ | $x$ | $z$ | $\det M$ | Number of positive eigenvalues |
|---|---|---|---|---|
| 0 | $-3$ | $-3-1/12$ | $-1/4$ | 0 |
| 1 | $-3$ | $-3+1/12$ | $1/4$ | 1 |
| 2 | $1/2$ | $-2/5$ | $-1/4$ | 2 |
| 3 | $1/2$ | $0$ | $1/4$ | 3 |

In fact $\det M=x^2+x(x+2)z$, and the upper two by two block has eigenvalues $x$ and $x+2$. Its Schur complement is $\det M/[x(x+2)]$. In particular
\[
 |\det H_r|=b^3/4,\quad \operatorname{sgn}H_r=2r-3,\quad
 (H_r^{-1})_{33}=\frac{x(x+2)}{b\det M}\ne0 .                     \tag{1}
\]
The billiard map is twisted at every link. Invertibility of the closed Hessian implies nondegeneracy of the return map. Indeed linearizing the reflection equations gives $H\delta s=0$, and the mixed derivatives $b\ne0$ identify two successive displacements with the initial position and momentum variation.

These data can be interpolated with a positive-curvature radial graph. At a mark the curvature is $1-R''$. All required second derivatives have magnitude at most $7/8$. For a smooth cutoff $\chi$ equal to one on $(-\infty,-1]$ and zero on $[0,\infty)$, with $0\le\chi\le1$, set
\[
 \psi(u)=\tfrac12 u^2\chi(\log |u|/A),\quad \psi(0)=0 .
\]
This is quadratic near zero and supported in $[-1,1]$. Its second derivative is $\chi+3\chi'/(2A)+\chi''/(2A^2)$ off zero. Taking $A$ large gives $\|\psi''\|_\infty<1+1/16$. Add to $1$ the disjoint bumps $(1-\kappa_i)\delta^2\psi((\theta-\theta_i)/\delta)$ at the marks, with $\delta$ sufficiently small. The radial graph is arbitrarily close to the unit circle in $C^1$, and $R''$ is bounded above by a number strictly less than one. Consequently $R^2+2(R')^2-RR''>0$ and the perimeter exceeds $L$. This construction allows large derivatives of higher orders.

## 2. Isolation and stability of the length

Choose a smooth nonnegative angular function $v$ positive outside the marks and flat at them. For example take a product of factors $\exp[-1/(1-\cos(\theta-\theta_i))]$ extended by zero at the marks. Replace $R$ by $R+uv$ for $u$ in a small open interval about zero. The prescribed jets, strict convexity and perimeter bound persist.

For each $q\ge2$ consider the length $P_q(\theta_1,\ldots,\theta_q,u)$ of the cyclic polygon, excluding consecutive coincidences but permitting every other repetition. Its critical points in the angles are exactly the $q$-link closed rays. At a critical configuration, the gradient with respect to each free planar vertex is a strictly positive multiple of the outward normal, since the two chords enter the domain. Since $e(\theta)\cdot\nu>0$, we have $\partial_u P_q>0$ whenever at least one vertex is unmarked. On the smooth hypersurface
\[
 P_q=L,\qquad \partial_uP_q>0 ,
\]
the critical values of the projection onto $u$ therefore include every parameter yielding such a ray. Indeed, when the angular gradient vanishes, the tangent equation of this hypersurface reduces to $\partial_u P_q\,du=0$. Sard's theorem and a countable union over $q$ exclude a null set. Fix a parameter outside it and denote this radial function by $R_*$. The only length-$L$ rays are the four marked triangles, up to ordering.

We record a stability fact. There is a $C^3$ ball about $R_*$ and an interval $I$ about $L$ such that every smooth graph in the ball having the prescribed two-jets at the marks has only the marked triangles at lengths in $I$. The interval can be taken below all the perimeters and above zero.

To see this, suppose there were extra rays for a sequence converging in $C^3$ to $R_*$ with ray lengths tending to $L$. For a chord of length $\ell$, write $a,a'$ for the positive normal components of its unit direction in absolute value at the endpoints. At short chords,
\[
 a=\kappa(s)\ell/2+O(\ell^2),\qquad a'=\kappa(s')\ell/2+O(\ell^2).
\]
The estimates are uniform by Taylor expansion and $C^3$ control. Thus $|\log a'-\log a|\le C\ell$ since curvature stays positive with bounded first derivative. The same inequality for longer chords follows from compactness and strict convexity of the limit. Reflection preserves this component in absolute value. Summing around the ray shows that if one chord tends to zero then all do, uniformly along that ray. Short chords make consistent progress along the oriented boundary, in one of the two directions, because reflection preserves the tangential component and the short arc has the same direction as that component at both ends. The short arc lengths then sum to at least the perimeter. Each such length is $\ell(1+O(\ell^2))$, contradicting the limit $L<|\partial\Omega_*|$.

Thus the chord lengths are bounded below, the number of links is bounded, and a subsequence converges to one of the ordered triangles. Its critical point is isolated uniformly in the allowed graphs. In a sufficiently small configuration chart the length gradient has derivative close to the fixed invertible Hessian, so it is injective there by the mean-value estimate after multiplication by the inverse Hessian. The prescribed points remain critical. This excludes the extra rays and proves stability.

In the rest of the proof use a smaller such ball and a real cutoff $\rho\in C_c^\infty(I)$ equal to one around $L$.

## 3. A local trace formula with a boundary weight

Let $D=\sqrt{-\Delta_{\rm Dir}}$ and let $B(t;s',s)$ be the boundary kernel obtained by taking the two outward normal derivatives of $\sin(tD)/D$. Write
\[
 B_f(t)=\int_{\partial\Omega} f(s) B(t;s,s)\,ds,\qquad
 {\cal W}(\lambda)=\langle w,\rho(t)e^{i\lambda t}\rangle .
\]
All boundary traces here are distributions in time. Hadamard's formula [HZ, Lemma 1] for a shape variation of outward normal speed $f$ gives
\[
 \dot w(t)=\tfrac t2 B_f(t).
\]
The outward sign follows from $(\lambda_k^2)'=-\int f|\partial_\nu\phi_k|^2\,ds$ for a normalized simple eigenfunction. At a multiple eigenvalue take the trace of the same quadratic form in an orthonormal basis of its eigenspace. Reversing both normal derivatives in $B$ leaves it unchanged.

For dilations the speed is $X\cdot\nu$ and the frequencies scale inversely. It follows that
\[
 -\partial_t w(t)=\tfrac12 B_{X\cdot\nu}(t)\quad (t>0).             \tag{2}
\]
The Poisson relation shows that $w$ is smooth on $I\setminus\{L\}$. In particular
\[
 i\lambda{\cal W}(\lambda)=\tfrac12
 \langle B_{X\cdot\nu},\rho(t)e^{i\lambda t}\rangle+O(\lambda^{-\infty}) .
                                                                        \tag{3}
\]
All one-sided frequency estimates below are for $\lambda\to+\infty$.

We give the local symbol calculation, since the relative phases and the placement of the weight matter. For any $a\in C_c^\infty(I)$ the Fourier pairing of $B_f$ against $a(t)e^{i\lambda t}$ is, modulo $O(\lambda^{-\infty})$, a sum over the six orderings of each of the four triangles of integrals
\[
 \lambda^{5/2}\int e^{i\lambda F(s_1,s_2,s_3)}
       f(s_1) A_a(s_1,s_2,s_3,\lambda)\,ds_1ds_2ds_3 .              \tag{4}
\]
Each amplitude is supported near its ordered configuration and has a classical expansion in nonpositive integer powers of $\lambda$. The leading coefficient at the critical point is
\[
 A_{a,0}=a(L)C_*,\qquad C_*\ne0,                                   \tag{5}
\]
with **the same complex constant for every ordering of every triangle**. The amplitudes are independent of $f$. Any finite number of coefficients in the resulting stationary phase expansions depends smoothly on a smooth one-parameter family of our graphs and weights.

### Justification of (4) and (5)

For precision about the Maslov factors we construct these branches using the causal free single layer. Let $V$ denote the free retarded fundamental solution restricted at both ends to the boundary, acting with arclength measure in space and by convolution in time. Let $\Lambda$ be the sum of the interior and exterior retarded Dirichlet-to-Neumann maps, using the outward normal of each region. Then
\[
                         V\Lambda=1 .                                \tag{6}
\]
Indeed prescribe the same smooth causal Dirichlet datum on both sides. The patched solution is continuous. Applying $\partial_t^2-\Delta$ in distributions gives a boundary source of density the sum of its two outward derivatives, by integration by parts. Retarded free propagation and restriction recover the datum. Green's representation for the interior solution with datum $g$ is
\[
 u(t,x)=-\int_{s<t}\int_{\partial\Omega}
      \partial_{\nu_y}[\sin((t-s)D)/D](x,y)g(s,y)\,dy\,ds ,
\]
where $dy$ denotes arclength. Thus at strictly positive time difference the interior map has kernel $-B$. We retain the entire map at time difference zero.

We use propagation for the Dirichlet boundary problem [MT, §7.4, (7.4.1) and Proposition 7.4.3] and the boundary trace calculation [HZ, §§2.3–2.6, Lemma 3 and Proposition 4]. At positive time difference a singularity of the interior map must follow a generalized ray from the incoming boundary covector. The same propagation bound applies upon taking the output normal derivative. In fact, microlocal smoothness up to the boundary in [MT, Appendix C] means that a tangential elliptic cutoff there gives a smooth function up to the boundary, so its normal trace is smooth too. For disjoint incoming and outgoing patches unrelated by the flow, the cut-off map consequently sends compactly supported distributions into smooth functions. Its kernel is smooth there by the closed graph theorem on each negative Sobolev space and the kernel theorem. A transverse exterior ray cannot return by convexity, so the exterior map contributes no singularity on our returning branches.

For the integrated diagonal kernel only equal initial and final boundary points with equal tangential covectors contribute. To see this, write the kernel covectors in time-difference and boundary coordinates as $(\tau,\zeta',-\zeta)$. An obstruction to the spatial diagonal pullback would need $\tau=0$ and $\zeta'=\zeta\ne0$. Both boundary covectors would then be nonzero, contradicting the propagation bound $|\zeta|\le|\tau|$. For the time distribution after integration, a singularity requires $\tau\ne0$ and $\zeta'=\zeta$. By time translation invariance the two space-time covectors then both have nonzero temporal components, so the two-sided propagation bound applies again.

These returns are periodic reflected rays, or gliding trajectories at tangency. The strictly positive curvature gives simple glancing. A gliding trajectory travels along the boundary and cannot close below the perimeter. In $I$ only the indicated triangles occur. Their tangential momentum divided by frequency has absolute value $1/2$, away from both tangency and normal incidence. Thus we can insert microlocal cutoffs equal to one near the indicated branches. The rest is smooth after the boundary trace on $I$. No hypothesis on fixed sets at other lengths is used.

Here are the local pieces of $V$, with temporal Fourier transform $\int e^{i\tau t}\cdot\,dt$ and $\tau>0$. They also follow from [HaZ, Proposition 4.1 and its proof], with their single layer twice ours.

* At the instantaneous diagonal on $|\zeta|/\tau<1$ bounded away from one, $V_0$ is elliptic pseudodifferential of order $-1$ with symbol $i/(2\tau\gamma)$, where $\zeta$ is tangential frequency and $\gamma=(1-\zeta^2/\tau^2)^{1/2}$. The symbol follows by flattening the tangent line and integrating the outgoing free resolvent in normal frequency. Equivalently the two-dimensional free kernel is $(2\pi)^{-1}(t^2-|x-y|^2)_+^{-1/2}$ for $t>0$. Near the diagonal use the signed chord distance instead of the arclength difference. This is a smooth change with derivative one at zero and makes the kernel the flat one. Localizing the transformed conormal kernel away from the two tangent directions gives the classical expansion and the same principal symbol.
* At distinct transverse endpoints there is a chord term $V_1$ with phase $\tau d_{ij}$ after time Fourier transform. Its leading amplitude is $c\,\tau^{-1/2}d_{ij}^{-1/2}$, where $c=e^{i\pi/4}/\sqrt{8\pi}$. This follows from the outgoing kernel $(i/4)H_0^{(1)}(\tau d_{ij})$, or directly from the positive-time square-root singularity above. The expansion is classical there. The tangential covectors at the endpoints are obtained by differentiation of the chord length. The mixed derivative is the product of the two incidence cosines divided by the length, hence positive. Thus the canonical relation is locally the graph of one step of the billiard map, with time advanced by the link length.

Let $Q$ be a microlocal inverse of $V_0$, with leading symbol $-2i\tau\gamma$. We explain why the three-link branch of $B$ equals, modulo smooth kernels,
\[
                     QV_1QV_1QV_1Q .                                 \tag{7}
\]
Fix the initial boundary point and direction near one marked, oriented start. Localize in time difference near the successive return times $0,d,2d,3d$ and in cotangent variables near the corresponding points. By shrinking the incoming neighborhood these successive steps are all transverse and separated in time. At the instantaneous diagonal (6) gives $\Lambda_0=Q$. Near the $k$th return, $1\le k\le3$, it gives
\[
                    V_0\Lambda_k+V_1\Lambda_{k-1}=0 .
\]
Indeed the only non-instantaneous predecessor through the free layer is the unique previous chord, determined by tracing the final position and tangential momentum backwards. This follows by strict convexity. There are no tangent predecessors on these patches. At time difference zero this predecessor would require a negative time difference for $\Lambda$, which causality excludes. At a positive return the identity on the right of (6) has zero kernel. Properly supported cutoffs can be taken equal to one near the successive graph points. Causality restricts all intermediate times to a bounded interval. The relations are microlocal identities modulo smooth kernels, so the recurrence is finite and requires no convergence assertion about a series over reflections. Since $B=-\Lambda_3$ on this return, (7) follows.

Compose the four pseudodifferential factors with the adjacent chord factors, retaining both intermediate arclength variables. In temporal Fourier variables these compositions multiply the leading amplitudes by the principal symbols evaluated on the corresponding chord covectors. More explicitly each elimination of a pseudodifferential variable uses the phase of the adjacent link plus $(s-u)\eta$ in $(u,\eta)$. Its Hessian in those variables has determinant $-1$ and signature zero. Therefore it produces no orbit-dependent phase. We have three factors of order $-1/2$ in the chord kernels and four of order one, giving $\tau^{5/2}$. At a marked configuration the product of the leading factors after removal of this power is
\[
                        C_*=(-2i\gamma)^4 c^3 d^{-3/2}.
\]
Only the common nonzero value is needed. The two orientations give the same product. In this computation the cosines are positive and the tangential momentum enters $Q$ through its square.

On restricting the last point to the first, the phase is $\tau(F-t)$. Multiplication by $a(t)$ and Fourier transformation in $t$ gives the phase $\lambda F$ and leading multiplier $a(F)$. This follows by stationary phase in $(t,\tau/\lambda)$ at $(F,1)$, again with signature zero. Multiplication by $f(s_1)$ is outside these operations. This proves (4)–(5). Retaining the two intermediate points avoids any projection through a focal point. In particular the open three-link phase is regular even when endpoint-only coordinates would fail. Its two internal stationarity equations have independent derivatives in the initial and final endpoint variables by the nonzero mixed derivatives of the first and last links.

For the smooth-dependence statement it suffices to study the coefficients. The local layer symbols above are obtained in smooth coordinates from the free kernel. Their coefficients, and those of their elliptic inverses, depend smoothly on smooth boundary parameters by the coordinate changes and symbol recursion. The finite compositions and stationary phase differentiations have the same property. Outside the returning patches the traced remainder is smooth for each fixed table and contributes no coefficient.

## 4. Variation of a single coefficient

From (3)–(5) and ordinary nondegenerate stationary phase,
\[
 {\cal W}(\lambda)\sim e^{i\lambda L}\sum_{j\ge0} W_j\lambda^{-j}.
\]
The outward dilation speed at every mark is one. The six orderings per triangle give
\[
 W_0=\frac{6(2\pi)^{3/2}C_*}{2i\sqrt{b^3/4}}
      \sum_{r=0}^3 e^{i\pi(2r-3)/4}=0.                                 \tag{8}
\]
This calculation holds for every allowed graph.

Let $j\ge1$, $n=2j+2$, and vary the radial function along a segment $R_u=R+u h$, $0\le u\le1$, within our ball of allowed graphs. Suppose $h$ and its derivatives of orders less than $n$ vanish at every mark. Allow its $n$th derivative to be nonzero only at the third vertices of $T_0,T_1$, with respective real values $a_0,a_1$. The normal speed is $f=h\,e(\theta)\cdot\nu_u$. Its jets through order $n$ at the marks, in arclength, have precisely the same vanishing and values as those of $h$. Here we used the radial normals and $ds/d\theta=1$ at the marks.

We claim that the coefficients before order $j$ are unchanged, and
\[
 W_j(R+h)-W_j(R)=
 D_j\sum_{r=0}^1 e^{i\pi(2r-3)/4}
       \big((H_r^{-1})_{33}\big)^{j+1}a_r,\qquad
 D_j=\frac{L(2\pi)^{3/2}C_*}{\sqrt{b^3/4}}\,
        \frac{(i/2)^{j+1}}{(j+1)!}\ne0.                              \tag{9}
\]
In particular these two real parameters prescribe an arbitrary complex change at order $j$.

To prove the claim, use the exact shape derivative with $a(t)=t\rho(t)/2$ in (4). At a stationary point the amplitude is divisible by a function of the first variable vanishing to order $2j+2$. The Gaussian term with $2j+2$ derivatives is the first possible nonzero term. In the stationary phase expansion at relative order $m$, a term involving $\ell$ factors of the cubic-and-higher phase remainder uses $2(m+\ell)$ derivatives in total. At least $3\ell$ are spent on that remainder. Thus at $m=j+1$ all $2j+2$ derivatives must land on $f$, and only the principal symbol with $\ell=0$ occurs. The Gaussian differential operator at this order is
\[
 \frac{(i/2)^{j+1}}{(j+1)!}
 \left(\sum_{p,q}(H^{-1})_{pq}\partial_{s_p}\partial_{s_q}\right)^{j+1}.
\]
For the chosen vertex its factor is the diagonal inverse entry in (9) raised to $j+1$, since permuting the order just relabels the Hessian. The two orderings starting there contribute identically. Their factor two cancels the half in $t\rho(t)/2$. Together with $\lambda^{5/2}\lambda^{-3/2}\lambda^{-j-1}=\lambda^{-j}$ this proves, for each $u$,
\[
 e^{-i\lambda L}\partial_u {\cal W}_u(\lambda)
 =S_j\lambda^{-j}+O_u(\lambda^{-j-1}),
\]
where $S_j$ is the right hand side of (9), independent of $u$.

For clarity, one can pass to differences without differentiating any asymptotic remainder. For each positive integer $k$ take the closed subset of $[0,1]$ where the last remainder is at most $kN^{-j-1}$ for every positive integer frequency $N$. Closedness follows from continuous differentiability of the time-tested trace along the segment [HZ, Lemma 1 and its proof]. These sets cover the interval by the pointwise bound. The union of their interiors is dense by the Baire theorem applied in every subinterval. Within any such interior integrate the estimate on a short segment and compare the endpoint expansions along integer frequencies. Their common phase is $e^{iNL}$. Uniqueness of coefficients gives $W'_m(u)=0$ for $m<j$ and $W'_j(u)=S_j$ there. These derivatives are continuous by the local coefficient calculation in §3 and (3), so the identities hold throughout the interval. This proves (9). By (1) both diagonal inverse entries are real and nonzero, and the two phases have ratio $i$. This proves the asserted real surjectivity.

## 5. A single smooth table

Start with $R_*$. Inductively, after killing the coefficients through $j-1$, choose $a_0,a_1$ in (9) so that the next coefficient becomes zero. Realize them by two disjoint bumps at the chosen marks, each of the form
\[
 \frac{a_r}{(2j+2)!}
 (\theta-\theta_{r,3})^{2j+2}
 \eta((\theta-\theta_{r,3})/\epsilon_j)
\]
in local angular coordinates, with $\eta$ smooth, compactly supported, equal to one near zero. Write $h_j$ for their sum. They have the required jets. Since $j+2<2j+2$, we can shrink $\epsilon_j$ to ensure
\[
                     \|h_j\|_{C^{j+2}}<\delta_0\,2^{-j},
\]
where $\delta_0$ is strictly smaller than the radius of the stability ball. Thus every segment remains in the ball. The size of the prescribed high derivatives has no restriction.

The series $R_\infty=R_*+\sum_{j\ge1}h_j$ converges in every $C^k$. Its two-jets and all four triangles are fixed, and the same interval $I$ works. For each fixed $j\ge1$ join the graph after step $j$ by a straight segment to $R_\infty$. The increment has zero jets through $2j+2$ at every mark. Formula (9) with $a_0=a_1=0$ therefore preserves all coefficients through order $j$. Equation (8) takes care of the leading one. All coefficients vanish for this single graph.

Consequently $\langle w,\rho e^{i\lambda t}\rangle=O(\lambda^{-\infty})$ at positive infinity. Reality of $w$ and $\rho$ gives rapid decay at negative infinity. Fourier inversion yields $\rho w\in C^\infty$, as required. The length is realized by four actual rays and is separated from both other periodic lengths and all perimeter multiples. This proves the theorem.

## References

- **[HZ]** H. Hezari and S. Zelditch, [*C∞ spectral rigidity of the ellipse*](https://msp.org/apde/2012/5-5/apde-v5-n5-p06-s.pdf), Analysis & PDE 5 (2012), 1105–1132. Lemma 1 and §§2.3–2.6 give the variational and microlocal inputs.
- **[HZ22]** H. Hezari and S. Zelditch, [*One can hear the shape of ellipses of small eccentricity*](https://arxiv.org/abs/1907.03882v2), Theorem 1.4 and §5.2. Equations (70)–(72) give a related boundary reduction.
- **[HaZ]** A. Hassell and S. Zelditch, [*Quantum ergodicity of boundary values of eigenfunctions*](https://arxiv.org/abs/math/0211140), §4, Proposition 4.1 in the arXiv text. This gives the local decomposition of the free layer away from tangency.
- **[KV]** I. Koval and A. Vig, [*Silent Orbits and Cancellations in the Wave Trace*](https://arxiv.org/abs/2408.09238v2), version of 27 October 2026. Theorem 1.1 and §2.3 explain the finite-order result and the all-orders question.
- **[MT]** R. B. Melrose and M. E. Taylor, [*Boundary Problems for Wave Equations with Grazing and Gliding Rays*](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/glide.pdf), §§7.3–7.4 and Appendix C.
- **[N]** A. Nifa, [*Spectral identities and closed-geodesic periods*](https://zenodo.org/records/24080426), Theorem 1.1, preprint.

