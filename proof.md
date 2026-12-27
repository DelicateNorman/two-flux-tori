# Two quasisymmetric flux surfaces

**Original question:** Finn Rudolph [1, Open Problem 2, p. 8].  
**Physics Commons proposers:** Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions.

## 1. What can two surfaces force?

Magnetic confinement motivates seeking configurations in which the magnetic field strength has a continuous angular symmetry, even though the whole magnetic field does not have a rotation symmetry. The distinction matters for guiding-centre motion [6]. The question in [1] is whether a single analytic three-dimensional equilibrium can realize exact quasisymmetry on **two different** nested tori without being axisymmetric.

An interval of quasisymmetric surfaces is a strong condition. Two isolated surfaces do not give the accumulation needed by analytic continuation. Also the two angle systems need not be matched to each other.

We give **partial results for review**:

- Intrinsic tests for quasisymmetry on a proposed torus and for lack of a rotation symmetry in the ambient field.
- A two-surface obstruction for the linearized vacuum problem at a toroidal field. We treat any two distinct meridional circles from the same family of toroidal coordinates. The proof compares radial propagation of the adjacent toroidal harmonics. It requires neither a small minor radius nor a bound on the mode number.
- A consequence for exact vacuum families analytic in a parameter, even when the two tori are supplied only along a sequence converging in $C^1$. We do not require a family of Boozer charts. A compactness version describes a necessary loss of uniform control in sequences of counterexamples near this geometry.

We do not settle the existence question for a single analytic equilibrium with arbitrary geometry, currents and pressure. The restrictions on the background and on continuation to the inside of the two tori are essential to our argument.

\newpage

## 2. The literature problem

Use the conventions of [1, §§1–2, 4] and the field-only meaning of axisymmetry in [2]. Let $U\subset\mathbb R^3$ be an open solid torus, the image of a smooth embedding of the circle times the open disk. Seek a nowhere-zero real-analytic field $B$ and smooth scalar pressure $p$ satisfying
$$
                  \nabla\cdot B=0,\qquad
                   (\nabla\times B)\times B=\nabla p .
$$
Pressure is locally analytic as its gradient is. Let $\Gamma$ be a simple closed field line. On $U\setminus\Gamma$ there must be a smooth bounded positive label $s$ with $\nabla s\ne0$, $B\cdot\nabla s=0$, with nested embedded torus levels $S_t$ surrounding $\Gamma$, shrinking to it as $t\downarrow0$. In the nested filling, the levels up through each attained $t$ together with $\Gamma$ form a compact neighborhood of $\Gamma$. Neither $p$ nor toroidal flux is required to be the label.

A level is quasisymmetric if it has $C^1$ angle coordinates $(\theta,\phi)$, a diffeomorphism onto the flat two-torus of periods $2\pi$, in which the restricted one-forms
$$
             \beta=B\cdot dx,\qquad
             \gamma=\frac{\nabla s\times B}{|\nabla s|^2}\cdot dx
$$
have constant coefficients, and $|B|=b(M\theta-N\phi)$ there for smooth periodic $b$ and coprime integers $M,N$. Constant $b$ is allowed. One can change the marking by an integer unimodular transformation.

Can **two distinct levels** be quasisymmetric with independently chosen data, while **no** $o,e\in\mathbb R^3$, $|e|=1$, satisfy
$$
       DB(x)[e\times(x-o)]=e\times B(x)\quad (x\in U)?              \tag{1}
$$
Condition (1) concerns the field itself; we do not demand that its rotation preserve the whole chosen domain or the given foliation.

\newpage

## 3. What the nearby results cover

Rudolph [1, Theorems 1–2] states rigidity with quasisymmetry throughout a nested filling and, for analytic fields, on an open interval of labels. The paper explicitly asks about two or more surfaces in §4. It reports a one-surface example; our arguments do not rely on that example.

The accompanying project [2] distinguishes the analytic-field cases. With a smooth label, **AnalyticAxisymmetry** concerns an interval and concludes (1). **AnalyticRigidity** uses an analytic label and accumulation at an attained label. **AnalyticOpenLine** allows a smooth label but assumes some point lies on no closed field line and uses accumulation at an attained label or at zero. These statements are stronger than simply requiring two isolated labels in their sampling hypotheses. We inspected their statements and definitions, without rebuilding the formal proofs.

Chiba [3, Theorem 12.1(a)] gives an accumulation result for an analytic shell with analytic flux and transform not a rational constant. The surface condition (12.1) there excludes the nonconstant profile with phase constant along field lines. We use the definition of [1], including that possibility. An accumulation result does not limit the count of isolated surfaces to one.

Plunk and Helander [4, §3 and Appendix F] derive a vacuum boundary condition about a purely toroidal background. Imposing it throughout a volume kills non-rigid modes. They study one selected surface, stating a one-surface limitation in the conclusions. We give a direct proof for two particular finite surfaces below. We make no inference from the impossibility throughout a volume to the impossibility on two arbitrary surfaces.

Dai, Zhang and Wu [5, Theorem 2 and §4] derive sharp estimates for low-order radial terms at a circular axis. We use the same vacuum scalar equation. The argument below concerns values on actual tori without truncating the radial expansion.

\newpage

## 4. Recognizing a quasisymmetric surface

Here is a test on a given smooth torus level from §2. The forms $\beta,\gamma$ are a coframe since $B$ is nonzero and tangent. Verify that both forms are closed on the surface. Write
$$
                  d_S |B|=a\beta+b\gamma .
$$
Then quasisymmetry is equivalent to closedness and
$$
                a(x)b(y)-a(y)b(x)=0\quad (x,y\in S).                 \tag{2}
$$
In particular a pair of points can witness failure of the directional condition.

To see this, closed forms give angular coordinates by integration. Their two period vectors on a homology basis are independent: the determinant of the period matrix is the integral of $\beta\wedge\gamma$ in a consistent orientation. Indeed on a parameter torus subtracting the constant forms with the same periods leaves exact forms, which do not affect the integral by Stokes' theorem. The coframe gives nonzero integral. Integrating the pair modulo its period lattice gives a local diffeomorphism. It is a covering by compactness and has one sheet since its map on fundamental groups is onto by the period construction. A linear normalization gives $2\pi$ angles.

Conversely, forms constant in the prescribed angles are closed, even if those angles are initially just $C^1$: locally the forms are exact, and inversion of the constant coefficient matrix shows that the angles are smooth. A one-phase profile has all its differentials in a fixed line of the coframe, giving (2). If (2) holds, in the integrated angles all gradients lie in a fixed line unless the profile is constant. In the nonconstant case all nonzero Fourier frequencies must lie in that line, by differentiating in the perpendicular direction. They are multiples of a single primitive integer vector. In a unimodular marking using this vector as the first row the function is smooth and depends only on the first angle. The constant case is immediate.

\newpage

## 5. A necessary condition without coordinates

On any such quasisymmetric surface define the scalar
$$
                           D_B=B\cdot\nabla |B| .
$$
Then $D_B$ is constant along **each connected regular arc** of a level of $|B|$ on the surface. The assertion need not identify different components.

Indeed $\beta(B)=|B|^2$ and $\gamma(B)=0$. In angles with constant coframe the angular velocity of $B$ is $|B|^2$ times a constant pair. Thus, for $\alpha=M\theta-N\phi$,
$$
                  D_B=C |B|^2 b'(\alpha)
$$
for a surface-dependent constant $C$, possibly zero. On a regular level the phase is locally constant along the level and so is $D_B$. This applies without any arithmetic restriction on the field lines. Equivalently
$$
                   d_S D_B\wedge d_S |B|=0 .                         \tag{3}
$$
At critical points the latter holds automatically. We need only necessity. In particular we do not infer quasisymmetry from (3).

This condition has two useful features for perturbation theory. It does not require differentiating any flux label, and for a purely toroidal field $B_0=\mathbf e_\varphi/R$ it has $D_{B_0}=0$ throughout the volume. Consequently the first variation of $D_B$ evaluated on moving tori involves no leading displacement term from evaluating $D_{B_0}$.

The same condition can be understood directly in terms of the strength measured on a field line. A given regular value on a connected level fixes the instantaneous rate of change along that line. At the toroidal background the level curves on a circular torus are toroidal circles except at the two extreme radii.

\newpage

## 6. Ruling out spurious rotation symmetries

Search for a Euclidean generator $K(x)=a+e\times x$ commuting with $B$. With $[v]_\times u=v\times u$, a sample of $x,B(x),J=DB(x)$ gives the linear equations
$$
               \big[\,J\quad [B]_\times-J[x]_\times\,\big]
                           \binom{a}{e}=0.                           \tag{4}
$$
A pure rotation requires $e\ne0$ and $a\cdot e=0$. These suffice since $o=e\times a/|e|^2$ gives $a=-e\times o$ and one may normalize speed. A screw with a nonzero axial translation does not suffice.

The global row span has dimension at most six. If no rotation commutes with the field, at most six points therefore suffice to exclude every rotation, by choosing a spanning set of rows. For exact data the following test avoids searching over possible axes.

Let $V$ be the kernel of the stacked rows and $E$ its projection to the $e$ component. If $E=0$ there is no rotation. If some translation $(t,0)\in V$ has $t$ nonorthogonal to some $e\in E$, one can add a multiple of this translation to a lift of $e$ to obtain zero pitch. Otherwise $a\cdot e$ descends to a well-defined quadratic form on $E$ since changes of lift do not change this value. With $E\ne0$, there is no rotation precisely when that form is positive or negative definite. An indefinite form has a nonzero null vector by continuity between signs, and a singular form has one in its kernel.

The program **rotation.py** does this over the rationals. A successful exclusion requires independent proof of the input values. Survival of a candidate only means these sample rows did not rule it out. The linear test is also valid for the axisymmetric limit in §2 even when a global rotation would move points outside the chosen domain.

\newpage

## 7. Two tori sharing a focal circle

Use cylindrical coordinates $(R,\varphi,Z)$ with $R>0$. For a fixed $c>0$, set
$$
               w=\frac{R+iZ-c}{R+iZ+c},\qquad r=|w|.
$$
Let $D_b=\{r<b\}$, $0<b<1$, in the meridional half-plane. Denote its solid of revolution by $\Omega_b$ and the boundary torus by $S_b$. The boundary circle of $D_b$ has center and radius
$$
             \left(\frac{c(1+b^2)}{1-b^2},0\right),\qquad
                            \frac{2cb}{1-b^2}.
$$
Thus the squared major radius minus the squared minor radius is always $c^2$. We consider $S_a,S_b$ with $0<a<b<1$. The focal circle is $R=c,\ Z=0$. These are not concentric circles in the ordinary meridional plane.

**Linear result.** Let $H$ be a smooth divergence-free and curl-free perturbation on a neighborhood of $\overline{\Omega_b}$. Suppose the first variation of $D_B$ about $B_0=\mathbf e_\varphi/R$ is independent of $\varphi$ on each of the two tori. Then every azimuthal harmonic of $H$ of order $|m|\ge2$ vanishes throughout $\Omega_b$. The harmonics of order one are infinitesimal tilts and transverse translations of $B_0$. Harmonics here refer to the cylindrical components, so the basis rotates with $\varphi$.

The zero mode requires separate treatment. In the application we have tangency to the moving outer torus and may normalize the circulation. Sections 8–13 prove the linear result, and §§14–17 explain its application to the exact problem.

\newpage

## 8. The scalar boundary problem

Subtract a constant multiple of $B_0$ from $H$ to make the circulation around the focal circle zero. The subtraction has only the zero mode. Since that loop generates the fundamental group and $H$ is curl-free, the remainder is the gradient of a single-valued potential. The potential is harmonic. Fix $m>0$ and write its $m$-th term $U(R,Z)e^{im\varphi}$; negative modes follow by conjugation. Set
$$
    L_m=\partial_R^2+\frac1R\partial_R+\partial_Z^2-\frac{m^2}{R^2},
      \qquad L_m U=0 .
$$

The first variation of strength is the toroidal component of $H$, which here has coefficient $imU/R$. Since $B_0\cdot\nabla=R^{-2}\partial_\varphi$, the variation of $D_B$ in this mode is
$$
     -\frac{U_R}{R^2}+\frac{im}{R^2}\frac{imU}{R}
        =-\frac{q}{R^2},\qquad q=U_R+\frac{m^2}{R}U .
$$
Thus
$$
                    q=0\quad\text{on }r=a,b.                        \tag{5}
$$
This gives the linear boundary operator of [4, Eqs. (31), (34)] with $P_1=-RU$, and agrees with the fixed-label strength variation in [5, Eq. (28)] up to the nonzero known factor. Here the condition arose by differentiating an ambient scalar; no matching between angles on the two surfaces was used.

The equation $q=0$ on a single circle is an oblique derivative condition. Treating it as an ordinary Dirichlet condition on $U$ would be wrong. The next step instead produces **two different** Dirichlet problems sharing the same traces on the selected tori.

\newpage

## 9. Adjacent harmonics

For $\sigma=\pm1$ set $A_\sigma U=U_R+\sigma m U/R$. Direct differentiation gives
$$
                  L_{m-\sigma} A_\sigma U=A_\sigma L_m U.            \tag{6}
$$
Alternatively take the horizontal Cartesian derivatives $\partial_x\mp i\partial_y$ of the full harmonic potential term. They change the azimuthal index by one and give precisely the two radial operations in (6).

Take $m\ge2$. Define
$$
 F_{m-1}=\frac{\sqrt R\, A_+U}{m^2-m},\qquad
 F_{m+1}=\frac{\sqrt R\, A_-U}{m^2+m}.
$$
Both denominators are nonzero. With $\Delta_2=\partial_R^2+\partial_Z^2$ the functions obey
$$
          \Delta_2 F_\ell=\frac{\ell^2-1/4}{R^2}F_\ell,
                       \qquad \ell=m-1,m+1,                         \tag{7}
$$
by conjugating $L_\ell$ with $\sqrt R$. Also
$$
          F_{m-1}-F_{m+1}=\frac{2\sqrt R}{m(m^2-1)}\,q .             \tag{8}
$$
At either boundary in (5) their common value is $-U/\sqrt R$.

The potentials in (7) are strictly positive. If the common outer value has fixed sign, one can compare solutions directly by a maximum principle. But the value need not have fixed sign, and its Fourier coefficients can be complex. The choice of two tori from §7 allows a separate comparison at each meridional frequency. In this comparison the different weights in (7), rather than the detailed shape of the common boundary value, determine the ordering.

\newpage

## 10. A radial propagation formula

Writing $w=r e^{i\theta}$, the inverse map $R+iZ=c(1+w)/(1-w)$ is conformal. Its scale factor is $2c/|1-w|^2$ and $R=c(1-r^2)/|1-w|^2$. Thus (7) becomes
$$
        \Delta_w F_\ell=\frac{4v_\ell}{(1-r^2)^2}F_\ell,\qquad
                             v_\ell=\ell^2-1/4.
$$
At angular Fourier index $j\in\mathbb Z$, put $k=|j|$. Each coefficient satisfies
$$
      f''+\frac1r f'-\frac{k^2}{r^2}f=\frac{4v_\ell}{(1-r^2)^2}f .
                                                                    \tag{9}
$$
The regular solution normalized at the origin by $f/r^k\to1$ is
$$
  f_{\ell k}(r)= r^k\sum_{i\ge0}d_i r^{2i},\qquad d_0=1,\qquad
  i(i+k)d_i=v_\ell\sum_{t=0}^{i-1}(i-t)d_t .                       \tag{10}
$$
All $d_i$ are positive. For convergence, fix $Q>1$. If $d_t\le C Q^t$ for $t<i$, then
$$
   d_i\le C Q^i\frac{v_\ell}{i(i+k)}
                      \sum_{j\ge1}j Q^{-j}.
$$
The last multiplier is below one for large $i$; increase $C$ for the initial segment. Thus the series and all its derivatives converge locally for $r<1$. Substitution gives (9).

Every bounded solution at the origin is a multiple of (10). By reduction of order an independent solution is $f_{\ell k}$ times a primitive of $1/(r f_{\ell k}^2)$, which gives an unbounded power for $k>0$ and a logarithm for $k=0$. Boundedness here uses smooth extension over the focal circle. It need not hold for a field given just between the two tori.

\newpage

## 11. Strict ordering and exclusion of higher modes

Set $u=f_{m-1,k}$, $v=f_{m+1,k}$. From (9) and $v_{m+1}-v_{m-1}=4m$,
$$
             [r(uv'-u'v)]'=\frac{16m r}{(1-r^2)^2}\,uv>0.
$$
The bracket vanishes at zero by (10). Hence $v/u$ increases strictly and the positive propagation factors satisfy
$$
  T_{m+1,k}<T_{m-1,k},\qquad
         T_{\ell,k}=\frac{f_{\ell k}(a)}{f_{\ell k}(b)} .            \tag{11}
$$
This includes the angularly constant coefficient $k=0$.

If the two functions of (7) have the same outer trace $h(\theta)$, their inner coefficients are $T_{\ell,|j|}\widehat h_j$. Equality of inner traces would therefore imply
$$
                (T_{m-1,|j|}-T_{m+1,|j|})\widehat h_j=0
                                  \quad(j\in\mathbb Z).
$$
By (11) every coefficient of $h$ vanishes. Thus $U=0$ on the outer boundary. The equation $L_m U=0$ gives $U=0$ inside: integrate against $R\bar U$ with the zero boundary value to obtain
$$
                 \int_{D_b}\left(R|\nabla U|^2+
                                    m^2|U|^2/R\right)dR\,dZ=0 .
$$
This establishes exclusion of all $|m|\ge2$.

More quantitatively, with the outer condition imposed but the inner condition relaxed, the $j$-th inner coefficient of the left side of (8) is exactly the positive difference in (11) times $\widehat h_j$. This specifies the residual of the first-order surface condition for any outer data arising from the harmonic problem. We make no claim that arbitrary $h$ can arise.

\newpage

## 12. Size of the propagation difference

For fixed $a,b,\ell$ and $k\to\infty$,
$$
 T_{\ell,k}=(a/b)^k\left[
     1-\frac{v_\ell}{k}
           \left(\frac{b^2}{1-b^2}-\frac{a^2}{1-a^2}\right)
                   +O(k^{-2})\right].                              \tag{12}
$$
Thus the two propagation factors differ at first relative order $1/k$. Their absolute difference is exponentially small at high meridional frequencies.

For a direct proof write $Y(r)=r^{-k} f_{\ell k}(r)$ and $G(t)=(1-t^2)^{-2}$. Integrating (9) twice gives
$$
          Y(r)=1+4v_\ell\int_0^r s\int_0^1
                       t^{2k+1}G(st)Y(st)\,dt\,ds.
$$
The integral operator including its prefactor has sup norm $O(1/k)$ on $[0,b]$. Hence $Y$ is one plus the operator applied to one, up to $O(k^{-2})$. Replacing $G(st)$ by $G(s)$ in that first iterate also costs $O(k^{-2})$, since $G$ has bounded derivative on $[0,b]$ and
$$
       \int_0^1 t^{2k+1}(1-t)\,dt=((2k+2)(2k+3))^{-1}.
$$
It follows that
$$
            Y(r)=1+\frac{v_\ell}{k+1}
                              \frac{r^2}{1-r^2}+O(k^{-2})
$$
uniformly there, proving (12) by division. This is an estimate for the two scalar propagation operators. The strict comparison in §11 is exact, not a stability assertion with a frequency-independent constant on arbitrary boundary data.

\newpage

## 13. The four rigid motions

When $m=1$, (6) says $q=U_R+U/R$ satisfies $L_0 q=0$. It vanishes on the outer torus so is identically zero by the weighted Dirichlet argument. Therefore $RU$ is independent of $R$ on each horizontal chord of $D_b$. Substitution into $L_1 U=0$ gives
$$
                            U=(A+BZ)/R
$$
for two complex constants. Together with the conjugate mode these are exactly the four real infinitesimal motions of the straight axis of rotation.

Indeed locally the unperturbed potential is the geometric angle $\varphi$. Pulling the potential back under translations in $x,y$ and rotations about $x,y$ gives the first variations
$$
       -\sin\varphi/R,\quad \cos\varphi/R,\quad
        -Z\cos\varphi/R,\quad -Z\sin\varphi/R .
$$
Taking gradients gives the variations of the pulled-back field. These computations are independent of the local branch of $\varphi$. They finish the linear result.

For use below define four linear measurements at $R=c,Z=0$. For $\alpha=0,\pi/2$ take
$$
 \frac{B_\varphi(\alpha)-B_\varphi(\alpha+\pi)}2,\qquad
 \frac{B_Z(\alpha)-B_Z(\alpha+\pi)}2 ,
$$
in this order, using cylindrical components at the respective points. They vanish on $B_0$ and their derivatives under the four motions in the order above form the matrix
$$
     \begin{pmatrix}
        -c^{-2}&0&0&0\\
         0&0&-c^{-1}&0\\
         0&-c^{-2}&0&0\\
         0&0&0&-c^{-1}
     \end{pmatrix}.
$$
Its determinant is $-c^{-6}$. The measurements need not isolate order one in an arbitrary field; they do so once the higher modes are excluded.

\newpage

## 14. Exact vacuum families

**Theorem.** Let $B_\epsilon$ be a jointly real-analytic family in space and one real parameter near $\{0\}\times\overline{\Omega_b}$ with $B_0=\mathbf e_\varphi/R$ and
$$
               \nabla\cdot B_\epsilon=0,\qquad
               \nabla\times B_\epsilon=0 .
$$
Suppose that for a sequence of nonzero parameters tending to zero there are two embedded tori tangent to $B_\epsilon$, converging as parametrized surfaces in $C^1$ to $S_a,S_b$ from §7, respectively. Suppose both tori are quasisymmetric as in §2. It suffices instead that each satisfy (3).

Then for every sufficiently small parameter the field near the reference solid torus is a rigid motion and constant rescaling of $B_0$. In particular it satisfies (1). If analytically defined on a larger connected domain containing this neighborhood, it satisfies the same rotation identity there.

The conclusion concerns the fields, not how the two surfaces were selected. In particular no joint analyticity of the surface labels, convergence of their derivatives off the tori, or relation between the two choices of angles is assumed. The requirement of a common open neighborhood of the **filled** reference solid torus is significant. The tori themselves need not stay circular. The theorem uses the special pair of shapes only at the reference parameter.

We first remove the trivial degrees of freedom, then take the first nonzero Taylor coefficient. In particular the theorem covers analytic families whose first derivative is identically zero or consists only of rigid motions. A mere vanishing of one first variation would not establish this conclusion.

\newpage

## 15. Fixing the frame and the circulation

Work in a slightly larger solid torus $\Omega_{b'}$, $b<b'<1$, with closure in the common domain after shrinking the parameter interval. We may use another intermediate torus for small motions so that all evaluations stay inside the original domain.

Use a four-parameter motion $T(x)=Qx+y$, consisting of rotation angles about the $x,y$ axes in a fixed order and a translation in their plane. Its pullback of a field $B$ is $Q^T B(Tx)$. Impose that the four measurements in §13 for this pullback vanish. At $\epsilon=0$ and the identity motion they vanish, and the matrix there is invertible. By the analytic implicit function theorem there is such a motion, analytic in $\epsilon$, starting at the identity.

Next multiply the pulled-back field by a constant depending analytically on $\epsilon$ so its circulation around the focal circle is $2\pi$. The circulation starts at $2\pi$ and remains nonzero. This scaling preserves the four zero measurements. Pull the tori back by the same motions. The hypotheses of tangency and (3) persist, and the tori still converge in $C^1$ to the given pair.

Denote the normalized field again by $B_\epsilon$. Suppose it is not identically $B_0$ near the reference solid torus. By analyticity some first nonzero coefficient occurs at a finite order $k\ge1$:
$$
                  B_\epsilon=B_0+\epsilon^k H+O(\epsilon^{k+1}).
$$
We may take this expansion in $C^2$ on any fixed compact subregion with interior containing $\overline{\Omega_b}$, by joint analyticity. The field $H$ has zero circulation and all four of its measurements vanish. It is divergence-free and curl-free. Thus in the notation of §8 it is the gradient of a single-valued harmonic potential. We will show it vanishes.

\newpage

## 16. Passing the conditions to the limits

Write $K$ for the first variation of $D_B$ at $B_0$ in the direction $H$. Since $D_{B_0}=0$ identically, $\epsilon^{-k}D_{B_\epsilon}\to K$ in $C^1$. Pull (3) back along either sequence of torus embeddings and divide by $\epsilon^k$. The $C^1$ convergence gives on the corresponding limit torus
$$
                             d_S K\wedge d_S(1/R)=0 .
$$
Except at the two extreme radii the derivative of $1/R$ in the meridional circle direction is nonzero, while its azimuthal derivative vanishes. Thus $\partial_\varphi K=0$ there and then everywhere by continuity. The linear result and the four measurements eliminate every nonzero harmonic.

It remains to remove the axisymmetric part. Let $u_0(R,Z)$ be the azimuthal mean of the potential for $H$; it is smooth and single-valued. Let $V_\epsilon$ denote the solid enclosed by the outer moving torus along the sequence. It lies inside the common domain for small parameters and converges in volume to $\Omega_b$. Indeed the torus is a small normal graph after reparametrization: nearest projection onto $S_b$ is a local diffeomorphism of degree one by $C^1$ convergence. The enclosed set changes only in a shrinking tubular neighborhood.

By the divergence theorem and tangency, since $B_0\cdot\nabla u_0=0$ pointwise,
$$
        0=\int_{V_\epsilon} B_\epsilon\cdot\nabla u_0
          =\int_{V_\epsilon}(B_\epsilon-B_0)\cdot\nabla u_0 .
$$
Divide by $\epsilon^k$ and pass to the limit to get
$$
             0=\int_{\Omega_b} H\cdot\nabla u_0
                      =\int_{\Omega_b}|\nabla u_0|^2 .
$$
Thus $H=0$ throughout the interior and then identically by harmonic continuation, a contradiction. Undoing the normalization proves §14. The rotation identity continues by analyticity even when the larger domain is not rotation invariant.

\newpage

## 17. A necessary condition even without parameter analyticity

Let a sequence of vacuum fields converge uniformly to $B_0$ on a fixed, slightly larger closed solid torus. Suppose each field has a pair of tori as in §14 converging in $C^1$. We may normalize the fields as in §15 by motions tending to the identity and by scaling. For this, uniform convergence gives convergence in all fixed derivative norms on smaller compact subdomains by interior harmonic estimates applied to Cartesian components. The four measurements as functions of the motion are therefore $C^1$ close on a small parameter ball to the unperturbed measurements. A zero exists near the origin: subtract the measurements multiplied by the inverse derivative at the reference from the parameter vector to get a contraction mapping the small ball into itself.

Call the normalized differences $H_j=B_j-B_0$. For any two fixed closed solid tori $K_1,K_2$ from the same coordinates with
$$
         K_1\subset\operatorname{int}K_2,\qquad
           \overline{\Omega_b}\subset\operatorname{int}K_2 ,
$$
both inside the available normalized domain and $K_1$ having nonempty interior, we must have, along indices with $H_j\ne0$,
$$
                   \frac{\|H_j\|_{\infty,K_1}}{\|H_j\|_{\infty,K_2}}
                              \longrightarrow 0.                    \tag{13}
$$
If not, divide by the denominator and use interior harmonic estimates and compactness to take a subsequence converging in $C^2$ on smaller compact sets to a nonzero field $H$. It inherits zero circulation and the four vanishing measurements. The proof in §16 applies with the denominator replacing $\epsilon^k$, since the linearization of $D_B$ has a remainder quadratic in the perturbation in $C^2$ on those sets. This forces $H=0$ by the same argument.

In particular a sequence with a bounded ratio of the larger norm to the smaller one cannot furnish counterexamples near these reference data. No such bound is automatic for harmonic functions.

\newpage

## 18. Numerical and symbolic checks

The program **identities.py** verifies (6)–(8) symbolically, including the conformal scale in the disk. It also recomputes the four-motion matrix directly from the Cartesian field $(-y,x,0)/(x^2+y^2)$ by applying $DB_0\,K-DK\,B_0$ for each velocity $K$. A reversed angular shift fails the operator identity, and a harmonic potential of coefficient $R^2$ at $m=2$ fails the boundary condition.

The program **transfer.py** uses rational arithmetic for (10) at $a=1/4$, $b=1/2$. For the tail, second differences of $i(i+k)d_i$ give
$$
    (i+1)(i+1+k)d_{i+1}
      =[2i(i+k)+v_\ell]d_i-(i-1)(i-1+k)d_{i-1}.
$$
Thus for $i\ge N\ge1$ the series term ratio is at most $r^2(2+v_\ell/(N+1)^2)$. If this is less than one, a geometric tail gives an upper bound and a partial sum gives a lower bound. At $N=90$ all 275 transfer pairs with $2\le m\le12$, $0\le k\le24$ separated strictly. The smallest certified gap exceeded $4.74\times10^{-9}$. At $m=2,k=0$ the two factors are approximately $0.854180$ and $0.288788$.

An independent numerical check starts with the harmonic coefficient
$$
      U=R^m\left[1+Z+Z^2+Z^3-
                         \frac{(1+3Z)R^2}{2(m+1)}\right].
$$
It satisfies $L_m U=0$ by differentiation. The program evaluates the two shifted traces by angular sampling on both circles, without imposing $q=0$. It then compares each inner coefficient with the outer coefficient times its predicted transfer. Across 128 real projections the largest discrepancy divided by one plus the inner magnitude was below $4\times10^{-16}$ in our run. Interchanging the channels raised it above $0.46$. These finite tests are not substitutes for (11).

\newpage

## 19. What an answer still has to show

For an example it is necessary to exhibit a field on the **whole solid torus** with scalar force balance, analyticity and absence of zeros, and the required smooth nested filling. Two selected tori must pass the definition in §2; the closed-coframe test of §4 is equivalent. Equation (3) alone is not enough. A rigorous finite certificate using §6 can then exclude a rotation, provided the fields and Jacobians at the test points have been verified. For analytic data this last check need not address the angular coordinates at all.

For a negative answer the proof would have to cover general equilibria including those with pressure, magnetic shear, or closed field lines. Neither an assumption of dense lines on both tori nor an assumption of common helicity is in the question. We did not infer smooth dependence of the angles on the flux label from surface-wise quasisymmetry.

Our restricted conclusion only excludes a vacuum branch through a specific reference geometry with the stated regularity or compactness properties. In particular:

- The separation of the two radial propagation factors uses a **shared** conformal coordinate centered on the same focal circle. Two arbitrary nested curves do not become circles centered at zero in this coordinate.
- Isolated nonlinear solutions need not lie on analytic branches issuing from the reference. A field given only on a hollow shell also allows additional radial solutions.
- Equilibrium with nonzero current need not have a harmonic scalar potential. The adjacent-mode identity in §9 does not address those source terms.

In terms of [1, Open Problem 2], exactly two isolated quasisymmetric tori in a non-axisymmetric analytic field are still a possibility outside the restrictions proved here. We have not verified a general solution of that problem.

\newpage

## 20. Sources

**[1]** Finn Rudolph, [*Quasisymmetric MHD equilibria with nested flux surfaces are axisymmetric*](https://arxiv.org/abs/2612.38852v1), submitted 23 December 2026. Definitions and Theorem 1 on pp. 1–2; §4, Theorem 2 and **Open Problem 2**, p. 8. The question is Rudolph's. The arguments in this note are for the restricted cases and verification tests above.

**[2]** F. Rudolph, [*quasisymmetry-lean*](https://github.com/finn-rudolph/quasisymmetry-lean/tree/0cf8fd578b51f12e71214f2035cbcd991de359fc), fixed revision. In particular the [nested equilibrium and rotation definitions](https://github.com/finn-rudolph/quasisymmetry-lean/blob/0cf8fd578b51f12e71214f2035cbcd991de359fc/QS/Defs/NestedEquilibrium.lean), and the project README under *Analytic fields*, with links to the statements in §3 of this note.

**[3]** F. Chiba, [*Rigidity of exactly quasisymmetric magnetohydrostatic equilibria on toroidal shells*](https://doi.org/10.5281/zenodo.25586361), 24 December 2026, Eq. (12.1) and Theorem 12.1, p. 27.

**[4]** G. G. Plunk and P. Helander, [*Quasi-axisymmetric magnetic fields: weakly non-axisymmetric case in a vacuum*](https://doi.org/10.1017/S0022377818000259), [preprint](https://arxiv.org/abs/1801.02990v2), §3, Eqs. (31)–(36), §6 and Appendix F.

**[5]** X. Dai, H. Zhang and T. Wu, [*Local Nonlinear Rigidity of Quasi-Axisymmetric Magnetohydrostatic Equilibria Near a Circular Axis*](https://arxiv.org/abs/2612.03976v2), revised 20 December 2026, Theorem 2, §4 and Eqs. (28)–(29).

**[6]** J. W. Burby, N. Kallinikos and R. S. MacKay, [*Some mathematics for quasi-symmetry*](https://arxiv.org/abs/1912.06468v1), introduction and discussion of symmetry of guiding-centre motion.
