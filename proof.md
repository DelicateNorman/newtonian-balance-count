# Balancing planar Newtonian centers

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal proposers of this submission. Literature question of Arustamyan, Cox, Lundberg, Perry and Rosen [1]. Partial results for review.

## 1. How many stationary locations?

A test particle can remain at rest in a frame rotating with a system of primaries if gravity and centrifugal acceleration balance. The Coriolis term is then zero. In the usual restricted problem the massive bodies must themselves be in relative equilibrium. The counting question in [1] allows a broader class: the Newtonian centers are prescribed, without imposing their own equations of motion.

For $n\ge2$, take pairwise distinct points $a_i\in\mathbb R^2$, positive $m_i$ and the effective potential
$$
        F(q)=\tfrac12 |q|^2+\sum_{i=1}^n \frac{m_i}{|q-a_i|},
        \qquad q\in\mathbb R^2\setminus\{a_1,\ldots,a_n\}.
$$
A nonzero rotation rate has been scaled out. Count distinct critical points, and let $N(n)$ be the maximum over configurations with all critical points nondegenerate. This gives the generic maximum in [1, §3]: any finite set of nondegenerate points persists under small perturbations, and Morse configurations are dense.

**Question [1, §4, Question 1].** Is
$$
                       N(n)=5n-5
$$
for every $n\ge2$? The question concerns ordinary inverse-distance potentials in the plane. Logarithmic potentials in point-mass lensing have a different force law. No restriction of the centers to a central configuration or the rotation center to the barycenter is intended.

\newpage

## 2. Results and prior work

[1, Theorems 2.1, 3.1 and 3.2] gives generic finiteness and bounds $5n-5$ and $4^{n+2}$. Section 3.2 discusses smaller mixed-volume estimates and its Conjecture 1 would imply an upper bound $(9n^2+n+2)2^{n-1}+1$. Zolotov [2, Theorem 4] bounds isolated critical points in arbitrary dimension. Zhou [3, Theorems 1.1 and 5.2] establishes finiteness for every configuration here, even for the complex equations on the distance cover. Finiteness alone does not answer Question 1.

**Partial theorem.** For every configuration in §1, even allowing degenerate critical points, the number of distinct real equilibria is at most
$$
      \boxed{2^{n-2}(9n^2-5n+8-18\delta)+n-1},
      \qquad \delta={\bf1}_{\{0\in\{a_i\}\}} .
$$
We get a count with multiplicity on all complex distance sheets, then subtract compulsory real equilibria on sheets with wrong signs. At $\delta=0$ the all-sheet complex count is exactly
$$
                 2^{n-2}(9n^2-n+4).
$$
This concerns the actual equations with their linked coefficients, not the mixed volume for independent coefficients. We do not resolve [1, Conjecture 1].

We also show that for centers on a line **through the origin** the sharp real maximum is $n+3$. For general positions we include a check of the regular-polygon lower construction in [1], making persistence under arbitrary small changes of the parameters explicit. In particular the lower bound applies to the generic maximum.

The exponential upper bound still leaves a large gap. The conjecture asks for a linear count on just the physical sheet.

\newpage

## 3. A sharp real count on a diameter

Take $a_i=(b_i,0)$ with distinct $b_i$. On each of the $n+1$ intervals of the punctured axis,
$$
 F_{xx}(x,0)=1+2\sum_i m_i |x-b_i|^{-3}>0 .
$$
The axial derivative runs from negative infinity to positive infinity and the transverse derivative is zero. This gives exactly $n+1$ axial points.

Off the axis change variables to $(x,h)$ with $h=x^2+y^2$. On either open half-plane this is invertible onto the convex region $h>x^2$. The potential becomes
$$
       V(x,h)=h/2+\sum_i m_i (h-2b_i x+b_i^2)^{-1/2}.
$$
Its Hessian is a positive weighted sum of outer products of the vectors $(-2b_i,1)$. They span the plane, so this Hessian is positive definite. There is at most one critical point in the new variables. If it exists, it gives a pair of nondegenerate minima, by invertibility of the change on each half.

For equality choose unit masses at $\pm1,\dots,\pm\lfloor n/2\rfloor$, and one more at zero if $n$ is odd. On the perpendicular bisector the condition for $y>0$ reduces to
$$
                     \sum_i (b_i^2+y^2)^{-3/2}=1 .
$$
The sum decreases strictly from a value larger than one to zero. At an axial equilibrium the mixed derivative vanishes. If $F_{yy}=0$ there, then $V_h=0$ and hence $V_x=0$ there as well. But the same strict convexity holds on the larger convex domain where all the affine denominators are positive. Its gradient already vanishes at the point giving the off-axis pair. Thus all the axial points are nondegenerate too.

\newpage

## 4. Splitting the distance roots

Use independent complex coordinates $z=x+iy$, $w=x-iy$, writing $\alpha_j$ and $\beta_j=\overline{\alpha_j}$ for the two coordinates of $a_j$. On the distance cover of [3], choose
$$
 r_j^2=(z-\alpha_j)(w-\beta_j),\qquad r_j\ne0 .
$$
We count zeros of both partial derivatives of the lifted potential $zw/2+\sum_j m_j/r_j$. In particular both signs of each square root are included. The physical points have $w=\bar z$ and all $r_j>0$.

Use a further cover splitting each distance as $r_j=u_j v_j$, where
$$
               u_j^2=z-\alpha_j,\qquad v_j^2=w-\beta_j .
$$
The first set lives on a compact Riemann surface $X$ over the $z$-sphere, the second on $Y$ over the $w$-sphere. We work on the product $X\times Y$.

Here are explicit charts. Off the $n$ marked points and infinity, each projection has degree $D=2^n$. A loop around a single marked point flips just that root, so the cover is connected. Over $\alpha_i$, $u_i$ is the local parameter; the other roots are analytic units, with arbitrary signs. Over infinity put
$$
 z=t^{-2},\qquad u_i=\epsilon_i t^{-1}(1-\alpha_i t^2)^{1/2}
$$
using the branch of the parenthetical root equal to one at zero. Simultaneously negating all signs is absorbed by negating $t$. Thus each special fiber contains $D/2$ points, each of index two. The same construction applies to $Y$.

Over finite points away from the marked fibers, each point of the original distance cover has exactly $D$ lifts to the product: choose all $u_j$, then $v_j=r_j/u_j$. These are local isomorphisms.

\newpage

## 5. The total count before boundary subtraction

Twice the two partial derivatives are
$$
       P=w-\sum_i \frac{m_i}{u_i^3 v_i},
       \qquad Q=z-\sum_i \frac{m_i}{u_i v_i^3}.
$$
We count the intersections of the zero divisors of these meromorphic functions on the compact product. Near poles this means first multiplying each function by the local equations of its polar fibers raised to their respective pole orders; count zeros of the resulting holomorphic pair.

Write $A=3nD/2$ and $B=(n+2)D/2$. The polar divisor of $P$ has vertical degree $A$: order three on each fiber over a point of $X$ with $u_i=0$. Its horizontal degree is $B$: order one at each $v_i=0$ and order two at each pole of $w$. Orders are measured at generic points of these fibers; the displayed terms give the exact orders. For $Q$ the two degrees are interchanged. Neither cleared equation vanishes identically on any boundary fiber, as the leading pole coefficients or its restriction at infinity show.

The zero and pole divisors of a meromorphic function are linearly equivalent. Vertical fibers have intersection zero with one another, horizontal fibers likewise, and one of each meet once transversely. Thus the intersection number is
$$
                   A^2+B^2=\frac{D^2}{4}
                   \big(9n^2+(n+2)^2\big).
$$
Here the degrees count fibers with multiplicity, not ramification-weighted base points.

For this to count isolated intersections we must exclude a common curve. We do this in §8 after inspecting the boundary. Sections 6 and 7 also give the local multiplicities that must be subtracted.

\newpage

## 6. The finite boundary and the ordinary ends

At finite $z,w$, a lone marked coordinate cannot give a common zero: one singular summand survives clearing. When $z=\alpha_i$ and $w=\beta_i$ the same is true, since both denominators belong to the same term. When $z=\alpha_i$, $w=\beta_j$, $i\ne j$, take parameters $u_i,v_j$. Multiply $P$ by $u_i^3 v_j$ and $Q$ by $u_i v_j^3$. The leading linear terms are respectively
$$
                  -m_i v_j/v_i,\qquad -m_j u_i/u_j ,
$$
with the units evaluated at the point. There is one simple intersection per such pair of lifted points. The total cost is $n(n-1)D^2/4$.

At $z=\infty$ the second function has a pole with nonzero leading coefficient unless $w$ is marked. If both coordinates are infinite the two coordinate terms dominate separately and give no intersection. It remains to take $z=t^{-2}$, $w=\beta_j+s^2$ with $s=v_j$ and $u_j=t^{-1}(1-\alpha_j t^2)^{1/2}$, choosing the sign of $t$. The cleared pair is
$$
\begin{aligned}
 sP &= s(\beta_j+s^2)-m_j t^3(1-\alpha_j t^2)^{-3/2}
                         -t^3s L,\\
 t^2s^3 Q &=s^3-m_j t^3(1-\alpha_j t^2)^{-1/2}
                         -t^3s^3 H ,
\end{aligned}
$$
with $L,H$ holomorphic near zero. For $\beta_j\ne0$, the first equation solves for $s=O(t^3)$; the second then vanishes to order exactly three. The symmetric end with $w=\infty$ gives the same multiplicity. These arguments cover the boundary when the origin is unoccupied.

\newpage

## 7. A center at the origin

Suppose $\alpha_j=\beta_j=0$ at the marked end of §6. Both cleared equations now start with the **same** homogeneous cubic $s^3-m_jt^3$. This changes the boundary subtraction.

The second equation reads
$$
                 s^3(1-t^3 H)=m_j t^3.
$$
Change local coordinate from $s$ to $\sigma=s(1-t^3H)^{1/3}$ using the analytic unit branch. Its zero set consists of three smooth branches $\sigma=\lambda t$, one for each $\lambda^3=m_j$. On each,
$$
                    s=\lambda t+O(t^4),\qquad
                    r_j=u_jv_j=s/t\longrightarrow\lambda\ne0 .
$$
The first equation minus the second is
$$
                      t^3s(-L+s^2H).
$$
It has order at least four on each branch. After exclusion of common curves in §8, the local intersection number is therefore at least twelve, by additivity over the branches. It is exactly twelve if $L(0,0)\ne0$. The same proof works at the transposed end. No assumption of noncancellation is needed for our bound.

One must account for this possibility even for strictly positive physical masses. Positivity does not prescribe the square-root signs on the compact product. For example, at $n=2$ and one central site the leading coefficient from the other site is a single nonzero term; at larger $n$ the argument uses only the lower bound.

The point at infinity here is not a physical equilibrium. Extra intersection multiplicity there reduces the budget for the finite solutions. It also explains why simply specializing a generic count without reexamining the boundary can give a nonsharp estimate.

\newpage

## 8. No common component

We give the finiteness step explicitly, using the meromorphic-distance idea of Zhou [3, §5.2]. It is needed here on the compact product, with both signs allowed.

If there were a common irreducible curve, it could not be a boundary fiber by §§5–7. On its compact normalization the functions $z,w,u_i,v_i,r_i$ are meromorphic. At least one of the $r_i$ is nonconstant. Otherwise the two constant squared distances from two distinct sites would confine $(x,y)$ to a finite set: subtract to get a line, then intersect it with a circle. The direction of the line is real up to scale and has nonzero squared norm, so the restriction of the circle equation is genuinely quadratic over $\mathbb C$. The lift has finite fibers.

A nonconstant meromorphic function on a compact connected Riemann surface must have a zero. But none of the $r_i$ can vanish on this normalization:

- In the finite interior all the factors are units. The common zeros on the finite boundary are isolated by §6.
- Over an infinite coordinate, the ordinary ends are isolated as well. At a possible exceptional end in §7, $r_j$ tends to a nonzero cube root of $m_j$ and all other distances have poles; the other coordinate tends to the marked value for $j$ alone.

This contradiction excludes a common curve. In particular the local branch orders used in §7 are finite. The argument requires two distinct sites; for one center at the origin a circle of physical equilibria is possible.

The intersection facts used here are the usual divisor calculus on a smooth projective surface [4]. The two compact curves of §4 can equivalently be taken as the smooth projective models of their respective simultaneous square-root equations.

\newpage

## 9. Total multiplicity on the finite distance cover

Let $C$ denote the sum of complex intersection multiplicities on the original finite collision-free distance cover, with all choices of signs. Multiply it by $D$ to pass to the product. Subtract from §5 the contributions listed in §§6–7:

$$
\begin{array}{l|r}
 \text{place}&\text{multiplicity in units of }D^2/4\\ \hline
 \text{total on the product}&9n^2+(n+2)^2\\
 \text{distinct marked labels}& n(n-1)\\
 \text{ordinary infinite ends}& 6(n-\delta)\\
 \text{central infinite ends}& \ge 24\delta
\end{array}
$$

The last two rows count both choices of which coordinate goes to infinity. Each base pair has $(D/2)^2$ lifted points. There is no other boundary contribution. Hence
$$
 \begin{aligned}
 DC&\le \frac{D^2}{4}
 \left[9n^2+(n+2)^2-n(n-1)-6n-18\delta\right],\\
 C&\le 2^{n-2}(9n^2-n+4-18\delta).
 \end{aligned}
$$
There is equality when $\delta=0$ and also when all exceptional ends have the minimum multiplicity of §7.

This count has no generic-coefficient hypothesis. In particular it uses that the same mass and center enter both derivatives. Counting instead with independent coefficients in equations after denominators have been cleared would not by itself establish these boundary corrections.

Each finite isolated solution contributes at least one. The local number is unchanged by using $x,y$ instead of $z,w$, by a nonsingular linear recombination of the two derivatives, or by clearing nonzero local denominators. We use these facts to pass to real counts next.

\newpage

## 10. Subtracting the other real sheets

For each of the $2^n$ sign vectors $e$ there is a real sheet $r_j=e_j|q-a_j|$. The real gradient on this sheet is
$$
 G_e(q)=q-\sum_i e_i m_i\frac{q-a_i}{|q-a_i|^3}.
$$
On a large counterclockwise circle its winding about zero is one. On each small counterclockwise circle about a single center it is also one: the dominant radial vector has the same winding even if its sign is reversed. The boundary orientation reverses the small circles. Therefore the sum of the local real degrees on each sheet is $1-n$.

At a real zero the absolute local degree is bounded by the local complex intersection multiplicity. To see this, take a sufficiently small ball in the complex coordinates $x,y$ about that zero, using the local analytic distance branches. There are no further complex zeros in the closed ball. Perturb the target by a small real vector that is a regular value on the real slice. The real zeros in the slice are simple and count with signs to the original real degree. They are also simple complex zeros. Their number cannot exceed the original local multiplicity by conservation of the number of zeros with multiplicity.

For clarity, this last local fact can also be seen by Weierstrass preparation. Use a generic linear direction giving finite orders for both equations along that line. Prepare both as monic polynomials in that direction with the target shift as parameter. The resultant in the remaining coordinate has vanishing order equal to the local length at zero; this follows by taking the determinant of multiplication by the second polynomial modulo the first over the one-variable local ring. The argument principle preserves the zero count of the resultant in a small disk under the shift. Each nearby simple intersection uses at least one unit, even for coincident projections.

Thus each nonphysical sign choice costs at least $n-1$ in §9. The sheets are distinct even above the same real position. Subtract $(2^n-1)(n-1)$ to get §2.

\newpage

## 11. A robust lower bound: angles

We verify the regular-polygon construction of [1, §3.3] with a nondegeneracy argument. Our centers need not solve their own dynamical equations. Put $k\ge3$ equal masses of size $M$ on the unit circle at the $k$th roots of unity. Write
$$
 U(r,\theta)=\sum_{\ell=0}^{k-1}
    (1+r^2-2r\cos(\theta-2\pi\ell/k))^{-1/2}.
$$
At any $r>0$, away from sites, the angular critical points are just the site rays and halfway rays. Their angular second derivatives are strictly negative and strictly positive, respectively.

Indeed for $d>0$ use
$$
           d^{-1/2}=\frac1\pi\int_0^\infty
              \frac{t^{-1/2}}{d+t}\,dt.
$$
For $t>0$ write $1+r^2+t=r(\lambda+\lambda^{-1})$ with $0<\lambda<1$. The sum over $\ell$ of the reciprocals in the integrand equals
$$
 \frac{k\lambda}{r(1-\lambda^2)}
       \frac{1-\lambda^{2k}}
            {1-2\lambda^k\cos(k\theta)+\lambda^{2k}},
$$
by summing the geometric Fourier series (only multiples of $k$ survive). This is strictly increasing in $\cos(k\theta)$ with strictly positive derivative. Differentiate the original integral in $\theta$ locally away from the sites: denominators are bounded below near zero and at infinity the derivatives are integrable. The claimed strict signs follow for each $t>0$ and persist in the integral.

Thus at radial roots on these rays the angular Hessian direction never vanishes. Reflection across the ray makes the mixed radial-angular derivative zero. We need only arrange simple radial roots.

\newpage

## 12. Radial roots surviving perturbation

For $n\ge4$ take $k=n-1$ and add a unit central mass. On a symmetry ray let $g(r)=U_r(r,\theta)$. The radial equation is
$$
                 h(r)=r-r^{-2}+M g(r)=0 .
$$
On each site ray its signs at $0^+,1^-,1^+,+\infty$ are respectively $-,+,-,+$. Thus there are at least two roots.

On each halfway ray, $g(0)=0$ and
$$
 g'(0)=\sum_\ell (3\cos^2(\theta-2\pi\ell/k)-1)=k/2
$$
by the roots-of-unity sums. Hence at some fixed small $b>0$ we have $g(b)>0$. Also $g(1)<0$ termwise. For sufficiently large $M$ the signs of $h$ at $0^+,b,1,+\infty$ are $-,+,-,+$. This gives at least three more roots per sector. The sign tests demand only lower bounds on the counts.

For $n=3$ instead take $k=3$ with no central mass. The radial equation is $r+Mg(r)=0$. The origin is a nondegenerate minimum with Hessian $(1+Mk/2)I$. Each site ray has an exterior root. Each halfway ray has at least two roots by the signs at $b,1,+\infty$. This gives at least ten points. For $n=2$ use §3.

In both polygon constructions a radial root at $r>0$ cannot have $g(r)=0$: the only possible positive zero of the central-case baseline is one, already excluded. Choose large $M$ avoiding critical values of minus the baseline divided by $g$, on the open sets where the ratio is defined. Sard's theorem permits this simultaneously on all rays. Thus every radial root is simple. By §11 all the counted points are nondegenerate and persist. This proves $N(n)\ge5n-5$.

\newpage

## 13. Independent algebra checks: two centers

To test in particular the subtraction at infinity, use collinear sites $(b_i,0)$ and signed complex distances $r_i$. This check directly counts roots rather than intersections at the compactification. The program accompanying the note verifies the indicated exact univariate facts.

On $y=0$ take $r_i=e_i(x-b_i)$, $e_i=\pm1$. The axial equations are
$$
           x-\sum_i\frac{e_i m_i}{(x-b_i)^2}=0 .
$$
Clearing by $d(x)=\prod_i(x-b_i)^2$ gives degree $2n+1$ with no roots at the sites. Write $p$ for the cleared polynomial. For every case tested, $p$ is square-free and $\gcd(p,p'-3d)=1$. Indeed the latter test excludes $\sum_i m_i/r_i^3=1$ at an axial solution, since the uncleared derivative is $1+2\sum_i m_i/r_i^3$. These tests ensure simplicity in both coordinates.

For $y\ne0$ put $T_i=m_i/r_i^3$. The two equations reduce to
$$
                  \sum_i T_i=1,\qquad \sum_i b_i T_i=0 .
$$
At two sites $(-1,1)$ along the axis, both weights are $1/2$. There are three choices for each distance. The difference of the two squared-distance equations then fixes $x$ and there are two choices for $y$. Zero height is excluded above. Together with the axial roots this gives
$$
                    4\cdot 5+3^2\cdot 2=38.
$$
At sites $(0,1)$ the equations would force the second weight to vanish, impossible, leaving just 20. We used masses $(3,5)$ in both tests. These are counts on the distance cover, not 38 or 20 physical locations.

\newpage

## 14. Three centers by distance interpolation

Use $(b_1,b_2,b_3)=(-2,1,4)$ or $(-2,0,4)$ and masses $(3,5,7)$. The axial count is $8\cdot7=56$. For off-axis points take $t=T_3$; §13 gives $T_1,T_2$ as affine functions of $t$. None of the weights may be zero.

The squared distances are values at $b_i$ of the monic quadratic $b^2-2xb+x^2+y^2$. The leading coefficient in interpolation is one precisely when
$$
 \sum_i X_i=1,\qquad X_i=c_i r_i^2,\qquad
 c_i=\frac{1}{\prod_{j\ne i}(b_i-b_j)} .
$$
For fixed $t$ take the product of $1-X_1-X_2-X_3$ over the 27 triples of cube roots
$$
                    X_i^3=c_i^3(m_i/T_i)^2.
$$
This rational function is computed by successive norms in the checker. A valid zero selects a triple. Each $r_i$ follows uniquely from its square and cube; interpolation gives $x$ and $y^2$. Again zero height is excluded by the axial test.

After cancellation, the numerator is square-free and coprime to the weight product and denominator. Thus there is exactly one triple per numerator root: all three cube-root choices for each index are locally analytic and distinct at such a parameter, so two vanishing factors would give a multiple root. Each selected triple gives two solutions. The respective degrees are 54 and 36, giving totals
$$
                 56+2\cdot54=164,\qquad
                 56+2\cdot36=128 .
$$
Both agree with §9. The calculation uses exact polynomial arithmetic; no numerical root clustering or choice of a real tolerance is needed.

\newpage

## 15. What a counterexample would require

At a physical critical point write $T_i=m_i/|q-a_i|^3$. The Hessian is
$$
 \nabla^2 F=(1-\textstyle\sum_i T_i) I+
      3\sum_i T_i\, d_i d_i^T,\qquad
     d_i=\frac{q-a_i}{|q-a_i|}.
$$
Its trace is $2+\sum_i T_i>0$. For Morse configurations there are therefore only saddles and minima. With $p$ minima and $s$ saddles, the winding calculation gives $p-s=1-n$. Consequently
$$
                p+s=2p+n-1 .
$$
The proposed ceiling is equivalent to at most $2n-2$ minima. To refute it one could certify **$2n-1$ distinct nondegenerate minima** for one configuration. There would be no need to find all its other equilibria or prove them nondegenerate: perturb into the Morse set while retaining those minima. Counts differing from the proposed maximum by just one are impossible in the Morse class.

A useful restriction follows from strict convexity in the squared distances. For any other admissible point $q'$ the tangent inequality for $u^{-1/2}$ at each squared distance gives, at an equilibrium $q$,
$$
 F(q')-F(q)\ \ge\ \tfrac12(1-\textstyle\sum_i T_i)|q'-q|^2 .
$$
Equality requires all squared distances to be unchanged. For noncollinear centers this forces $q'=q$ by subtraction. Thus at most one equilibrium can have $\sum_i T_i\le1$ in that case, and it is a strict global minimum if it exists. Counting minima in the remaining region is the unresolved difficulty. The complex count does not control their distribution sharply enough.

\newpage

## 16. A test for proposed minimum certificates

Specify distinct rational centers, positive rational masses and disjoint closed balls of radii $R>0$ with rational data. To guarantee a unique nondegenerate minimum inside one ball of center $q$, it suffices to have
$$
        |\nabla F(q)|\le E,\qquad
        \nabla^2 F(p)\succ (E/R)I\quad (|p-q|\le R).
$$
Integrating on radii gives strictly positive outward derivative on the boundary. Thus a minimum lies in the interior and strict convexity gives uniqueness.

For each site set $v=q-a_i$, $s=v^Tv$, and enclose $\sqrt{s}$ between $\ell$ and $h$ by integer square root at scale $10^{35}$ with one unit added to the upper endpoint. Require $\ell>R$. Write
$$
         L_i=m_i/(s h),\qquad U_i=m_i/(s\ell).
$$
Use $E=\|q-\sum_i L_i v_i\|_1+\sum_i (U_i-L_i)h_i$, indexing $v,\ell,h$ by site. At the center the Hessian dominates
$$
            B=I+\sum_i(3L_i v_i v_i^T/s_i-U_i I).
$$
Along a unit direction, the derivative of a site's Hessian term has norm at most $12m_i/|p-a_i|^4$: differentiating the scalar inverse cube costs at most six in these units since $\|3dd^T-I\|=2$, and differentiating the direction costs at most another six.

Consequently the test is strict positivity of the leading entry and determinant of
$$
             B-\left(E/R+\sum_i 12m_i R/(\ell_i-R)^4\right)I.
$$
This is entirely rational. It is sufficient only: rejection does not imply absence of a minimum. The count in §15 uses nondegenerate minima and requires no certificate for the rest of the plane.

\newpage

## 17. Two examples and a negative control

**Four sites.** Three unit masses nearly form an equilateral triangle; the central mass is $1/1000$. Six rational balls of radius $10^{-8}$ pass §16. Thus $N(4)\ge15$. The checker rejects a seventh ball containing a saddle, a tiny ball far from equilibrium, a duplicate, a ball meeting a center and a zero-radius input.

**Nine sites.** A numerical search suggested two staggered squares. Take unit masses at $(\pm1,0),(0,\pm1)$, mass $0.024$ at each of the four $(\pm0.15,\pm0.15)$, and mass $0.00024$ at zero. In the supplied certificate the 16 ball centers are quarter-turn orbits of four representatives: two on the positive horizontal axis and two on the positive diagonal. Their first coordinates start with
$$
           0.031505,\quad 0.270328,\quad 0.304730,\quad 1.124173 .
$$
Use the full rationals in the file and radius $10^{-10}$. All pass §16. This gives $N(9)\ge40$. Neither example exceeds the proposed ceiling.

**Independent enclosure.** At 192-bit precision using Arb, on the square of half-width $R$ around each proposed center $q$, let $J$ be the inverse Hessian at $q$. For
$$
                  p\longmapsto p-J\nabla F(p)
$$
the displacement of $q$ in maximum norm is below $R/10$. Both absolute row sums of the derivative are below $1/10$ on the square. Thus this map contracts into the central square of half-width $R/5$, itself inside the ball, giving a critical point there.

The interval Hessian is positive definite throughout each of the 22 accepted squares. For the four-site saddle test at $(-0.534724956493248828,0)$ with radius $10^{-8}$ the contraction still works but the determinant lies between $-10.205$ and $-10.204$. Thus a small residual alone would be inadequate.

\newpage

## 18. Sources and status

[1] N. Arustamyan, C. Cox, E. Lundberg, S. Perry and Z. Rosen, [On the Number of Equilibria Balancing Newtonian Point Masses with a Central Force](https://arxiv.org/abs/2106.11416v1), 2021, [journal record](https://doi.org/10.1063/5.0060237). Our references are to the preprint. See Problem 1, Theorem 2.1, Theorems 3.1–3.2, §3.2 and the final Question 1 on p. 13. We use the gradient of (1), with the masses in the sums as in (3). For a polygon of $k$ vertices the halfway rays in §12 are at $(2j+1)\pi/k$.

[2] V. Zolotov, [Upper bounds for the number of isolated critical points via the Thom–Milnor theorem](https://arxiv.org/abs/2307.00312v2), §4, Theorem 4, for isolated critical points with general dimension allowed.

[3] Q. Zhou, [Equilibrium finiteness and Saari's conjecture for the planar circular restricted N-body problem](https://arxiv.org/abs/2611.33570v1), 25 November 2026, Theorems 1.1 and 5.2. The paper explicitly distinguishes finiteness from improved numerical bounds on p. 2. Our distance coordinates and the no-curve argument use this work.

[4] The Stacks Project, [computing intersection multiplicities](https://stacks.math.columbia.edu/tag/0B01) and [intersection products and rational equivalence](https://stacks.math.columbia.edu/tag/0B0F). We use proper intersections on a smooth surface over $\mathbb C$, with the ordinary local length for two curves meeting in isolated points.

The source question is credited to [1]. We have not located a general answer. We offer the count, real estimates and certificate tests for review, without claiming priority for their individual ingredients. The maximum for the narrower class of self-consistent rotating primaries is not the optimization in this note.
