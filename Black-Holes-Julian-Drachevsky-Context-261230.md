# Black holes — Julian Drachevsky: full context for Codex

**Prepared:** 2026-12-30.  
**Topic:** Alexander Stepanov's ongoing discussion with Julian Drachevsky (Юлиан Драчевский) on alleged contradictions in general relativity and the existence of black holes.  
**Purpose:** Transfer the earlier ChatGPT discussion to a new Codex session without losing the technical and historical context.  
**Language:** English technical narrative, preserved Russian excerpts, and Russian proposed public-facing replies.

## 0. What this handoff is and is not

The earlier conversations were recovered through ChatGPT's history/context retrieval. The available results contain conversation dates, summaries of user messages and assistant answers, and several short literal Russian phrases. They do not expose the original chat title, URL, complete transcript, or the bytes of Julian's May DOCX.

This is consequently an extensive, source-checked reconstruction, **not a verbatim transcript**. The account below distinguishes:
- **Recovered:** information explicitly supported by the historical conversation retrieval.
- **Reconstructed:** a mathematical explanation supplied here to make the earlier arguments reproducible.
- **Unresolved:** material that must be checked against Julian's actual text or document before attributing further claims to him.

Companion files:
- Black-Holes-Julian-Drachevsky-Source-Record.md — chronological retrieval record, exact fragments available, and provenance.
- black_holes_metric_checks.py — independent symbolic sanity checks for the Schwarzschild, Eddington–Finkelstein and Lemaître formulas, curvature and free-fall time. Uses Python 3 and SymPy.

## 1. User's intent and working style

Alexander is a technically sophisticated reader who wants a scientific assessment of Julian's arguments, not an appeal to authority or a generic popular account of black holes. Alexander expressed strong skepticism about Julian's position ("I'd say he asserts total BS"), but wants a fair, strictly verified analysis of the actual claims.

Useful operating principles for continuing this particular task:
- Separate an algebraic statement from its physical interpretation. Julian can correctly notice a property of a coordinate chart while drawing an incorrect conclusion.
- Work from the metric, invariants, chart domains, geodesics and explicit counterexamples. Explain in plain language afterward.
- Provide precise proof links, preferably original papers, lecture notes or original observational results.
- Quote the opponent accurately. Never put reconstructed wording into quotation marks as if Julian wrote it.
- Treat classical mathematical consistency, physical formation mechanisms, empirical evidence, and quantum-gravity open problems as distinct questions.
- Russian is appropriate for replies to Julian and for quotations. English is fine for technical working notes. An earlier user preference was for intelligible Russian wording rather than an overly abstract response.

## 2. Chronology of the recovered discussion

All timestamps below are UTC; Moscow is UTC+3. This explains why the April 7 late-evening UTC exchange is dated April 8 in Moscow.

### 2026-04-07 23:17 UTC — first analysis (April 8, 02:17 Moscow)

Alexander requested scientific verification of Julian's view that black holes should not exist. Recovered themes: alleged violation of causality, time reversal, bright quasars, purported divergent curvature at the horizon, interchange of time and radial coordinate roles, topology of the interior/exterior, and the suggestion that the horizon reflects light.

The assistant replied that a future event horizon is a null causal boundary; time reversal turns the future black-hole region into a white-hole region; quasar emission comes from exterior matter; Schwarzschild curvature is finite at the horizon; timelike and null curves can pass through it inward. The change in causal character of the Schwarzschild coordinate directions inside the horizon is real, but does not invalidate the Lorentzian metric.

### 2026-04-08 10:10–10:19 UTC — numbered follow-up

Alexander presented a follow-up from Julian. Recovered subjects: Lemaître coordinate transformations, supposedly self-intersecting or touching worldlines, allegedly divergent interval between exterior and interior, signature reversal, and purported separation into two spaces. A further exchange discussed the Schwarzschild interior solution for a constant-density star.

At 10:11 UTC the earlier answer distinguished a coordinate singularity from a physical or topological rupture, exhibited regular horizon-crossing coordinate systems, and gave the proper time from the horizon to the central singularity for radial fall from rest at infinity:
$$
\Delta\tau = \frac{4GM}{3c^3}.
$$

At 10:18:53 UTC the earlier answer explicitly assessed points 1, 2, 4 and 5 as incorrect, and point 3 as containing a correct observation about Schwarzschild coordinates with an incorrect inference. The exact original numbered text is missing, so do not claim a fully established point-to-topic numbering. Point 3's coordinate-role observation is specifically recovered.

The assistant also distinguished the Schwarzschild vacuum exterior metric continued inside its event horizon from the Schwarzschild interior constant-density static fluid solution. It cited the Buchdahl bound for a regular isotropic star, $R>9r_s/8$ under the relevant hypotheses.

### 2026-05-12 19:06 UTC — Julian's DOCX «Опровержения»

Alexander supplied or discussed a DOCX from Julian, titled/described «Опровержения», requested strict verification, and asked whether DOCX, ODT or PDF would be preferable.

The recovered discussion covers Lemaître, coordinate discontinuity, disconnected manifolds, curvature invariants, worldline continuity, Oppenheimer–Snyder dust collapse, pressure and the Chandrasekhar/Oppenheimer–Volkoff limits, dark matter, and electromagnetic radiation.

Literal Russian fragments surfaced by history retrieval (not full sentences, and exact original speaker/context must be verified against the file):
- «Леметр подправил метрику»
- «разрывное преобразование координат»
- «два несвязанных между собой пространства (многообразия)»
- «мировая линия терпит там разрыв»
- «давление… остановит гравитационный коллапс»

The earlier reply at 19:06:46 UTC addressed these by showing regular horizon-crossing charts; finite Kretschmann curvature at the horizon and divergence at $r=0$; finite proper time and continuous causal geodesics; formation of a horizon in the Oppenheimer–Snyder collapse model; limits of pressure support; the irrelevance of the mere existence of dark matter to a mathematical dust-collapse example; and the exterior origin of observed electromagnetic radiation.

### 2026-05-12 20:52 UTC — wording clarified

Alexander wanted a clearer, less abstract explanation. The historical answer's recovered concise Russian formulation:

> Ты обнаружил не разрыв пространства-времени, а границу применимости шварцшильдовских координат. Это разные вещи.

This is the principal concise conclusion of the coordinate-chart dispute. The original source documents are still needed to review any more specific expressions or calculations.

### 2026-12-30 — recovery and handoff

Alexander requested the previous session with Julian, then changed the deliverable to a full Markdown context for a new Codex session. Exact chat title/link not recovered. Library searches for «Опровержения», «Драчевский», Black Holes and variants found no matching source file. Do not treat this as proof that the original upload was deleted or does not exist.

## 3. Map of disputed claims

The following rows summarize **recovered topics**. Their statements are paraphrases, not quotations or a reproduction of Julian's original numbering.

| Topic or claim | Scientific assessment | Main check |
|---|---|---|
| Black holes should not exist because their horizons contradict causality | Incorrect in classical GR | Causal cones in a horizon-regular chart, and global event-horizon definition |
| Time reversal supposedly proves a contradiction | Incorrect inference | Future and past horizons; time-reversing a solution changes its time orientation and physical initial/boundary data |
| The horizon reflects light or makes a light trajectory turn back | Incorrect as a general claim | Ingoing radial null geodesic in advanced EF coordinates crosses at finite affine parameter; a classical event horizon is not a material surface |
| Curvature diverges at $r=r_s$ | Incorrect for the positive-mass Schwarzschild solution | Kretschmann scalar, smooth nondegenerate metric at horizon |
| The sign change of $g_{tt}$ and $g_{rr}$ invalidates the metric | Coordinate observation correct; inference false | Eigenvalue signature remains $(-,+,+,+)$ up to ordering |
| Lemaître modified the physical metric or used an inadmissible discontinuous transformation | Incorrect as applied to the standard Lemaître extension. Exact alleged calculation not recovered | Coordinate substitution and Jacobian on the overlap, regular extension |
| Exterior and interior are two disconnected manifolds | Incorrect for Schwarzschild spacetime with its horizon included | Explicit connected horizon-crossing chart and Kruskal extension |
| Worldline breaks, touches or crosses itself at horizon; outside–inside interval diverges | Incorrect for the cited infalling causal curves | Explicit finite proper time and smooth geodesic; distinguish coordinate distance/time from invariant separation |
| Schwarzschild interior solution represents a second black-hole solution or proves one cannot exist | Confuses a static material solution with interior region of vacuum solution | Interior fluid metric, matching at stellar surface, finite pressure, Buchdahl bound |
| Oppenheimer–Snyder only models pressureless dust and therefore collapse is impossible if pressure exists | Assumption correct; universal inference false | Exact collapsing solution, TOV equilibrium conditions and singularity theorems under their stated hypotheses |
| Increasing pressure always stops collapse | Not generally true | Pressure's gravitational contribution, limits to stable hydrostatic equilibrium |
| Chandrasekhar and OV limits demonstrate universal rescue from collapse | Incorrect interpretation | These are limits to classes of supported configurations; actual outcome depends on mass, equation of state and dynamics |
| Dark matter invalidates an idealized dust collapse calculation | No such implication | Dust is a stress-energy model, not an identification of all real matter |
| Bright quasars, EM/radio observations contradict existence of black holes | Incorrect inference | Accretion flow, jets and lensed exterior photons can be luminous; event horizon constrains signals from the interior |

## 4. Mathematical foundation and notation

Use the usual Lorentzian sign convention $(-,+,+,+)$.

- $M$ = physical mass.
- $m=GM/c^2$ = mass in length units.
- $r_s=2m=2GM/c^2$ = Schwarzschild radius.
- $f(r)=1-r_s/r$.
- $d\Omega^2=d\theta^2+\sin^2\theta\,d\phi^2$.

Most of Sections 4–9 use geometrized units $G=c=1$ (time measured in length units, mass parameter $m$). Conversion back to SI is explicit for the proper time and curvature below. To use ordinary seconds in the expression for the Schwarzschild line element, replace $dt$ by $c\,dt$ when $t$ is in seconds.

For a spherically symmetric vacuum exterior:
$$
ds^2=-f\,dt^2+\frac{dr^2}{f}+r^2d\Omega^2 .
$$

At $r=r_s$, the $t,r$ coordinate representation becomes singular: $g_{tt}\to0$ and $g_{rr}\to\infty$. That does not determine whether the manifold or its metric is singular there.

For $r>r_s$, $g_{tt}<0$ and $g_{rr}>0$. For $0<r<r_s$, their signs reverse. However, the total number of timelike and spacelike directions remains one and three. The norm of the Schwarzschild Killing field $\partial_t$ changes sign; in the future interior the areal radius must decrease along future-directed causal curves. This is a geometric statement about causal structure, with no switch to a different physical signature.

A coordinate chart must be a diffeomorphism onto an open subset of $\mathbb R^4$. It need not cover the whole spacetime. The regularity of transition functions is a condition on the **overlap of charts**, not on an excluded boundary where the old chart has no coordinate value.

## 5. Eddington–Finkelstein — direct counterexample to the alleged horizon rupture

Let
$$
r_*=r+r_s\ln\left|\frac r{r_s}-1\right|,\qquad
v=t+r_* .
$$
On the common domain, $dr_*/dr=f^{-1}$ and $dt=dv-dr/f$.

Substitution into the same Schwarzschild line element gives
$$
\boxed{ds^2=-f\,dv^2+2\,dv\,dr+r^2d\Omega^2.}
$$

The $(v,r)$ block is
$$
g_{(v,r)}=\begin{pmatrix}-f&1\\1&0\end{pmatrix},\qquad
\det g_{(v,r)}=-1.
$$
The four-dimensional determinant is $-r^4\sin^2\theta$ in this angular chart, nonzero at $r_s>0$ away from the polar-coordinate artifacts. The metric components are smooth there. Its inverse also exists:
$$
g^{(v,r)}=\begin{pmatrix}0&1\\1&f\end{pmatrix}.
$$

The determinant of the $(v,r)$ block alone is enough to rule out degeneracy at the horizon, and its negative sign means one positive and one negative eigenvalue. Together with the angular directions it establishes the unchanged Lorentzian signature in this regular chart.

This construction also establishes what the coordinate extension actually does. On $r>r_s$, it agrees exactly with the old metric via a smooth change of variables. The new expression extends smoothly across $r_s$ to a domain including the future interior. The old Schwarzschild time generally has no finite coordinate at a future-horizon crossing. Requiring the old chart to remain valid there assumes the very point in dispute.

For radial null curves,
$$
0=-f\,dv^2+2\,dv\,dr .
$$
There are ingoing rays with $v=\mathrm{const}$ (future-directed as $r$ decreases) and outgoing rays with $dr/dv=f/2$. For the latter, $dr/dv>0$ outside and $dr/dv<0$ in the future interior. On the horizon $f=0$, the outgoing generators remain at constant radius. This is the causal boundary behavior, not a physical reflection mechanism.

In fact the gradient normal to a surface of constant $r$ has squared norm $g^{rr}=f$. At $r=r_s$ it is null, confirming the nature of the horizon. An explicit continuous null curve crossing the surface, and the timelike example below, disprove the universal claim that exterior and interior cannot be connected by worldlines.

Reference: Carroll, Lecture Notes on General Relativity, Chapter 7, especially the Eddington–Finkelstein derivation and causal structure (see R1 below).

## 6. Lemaître — answer to the supposed discontinuity or metric "correction"

The Lemaître coordinates are particularly relevant to Julian's May document. A direct derivation from the Schwarzschild metric is desirable before arguing verbally.

Denote the infalling time coordinate by $\tau$ and the comoving radial label by $\rho$ (here $\rho$ is a coordinate, not density):
$$
d\tau=dt+\frac{\sqrt{r_s/r}}{f}\,dr,\qquad
d\rho=dt+\frac{\sqrt{r/r_s}}{f}\,dr .
$$
On either original chart domain where $f\ne0$, their difference is
$$
d\rho-d\tau=\sqrt{\frac r{r_s}}\,dr.
$$
The Jacobian determinant of the displayed transformation is $\sqrt{r/r_s}$ on the original overlap, nonzero for positive $r$. Integrating the difference with a convenient zero of the coordinates:
$$
\rho-\tau=\frac23\frac{r^{3/2}}{\sqrt{r_s}},\qquad
r=\left[\frac32\sqrt{r_s}(\rho-\tau)\right]^{2/3}.
$$
Direct substitution yields
$$
\boxed{ds^2=-d\tau^2+\frac{r_s}{r}\,d\rho^2+r^2d\Omega^2.}
$$
In the domain $\rho-\tau>0$ the expression includes the regular future-horizon crossing at $\rho-\tau=2r_s/3$. The $(\tau,\rho)$ metric block becomes $\mathrm{diag}(-1,1)$ at the horizon. For constant $\rho,\theta,\phi$ the proper time is $\tau$ and these curves describe radial geodesic free fall from rest at infinity.

The standard transformation has coefficients singular at the boundary of the Schwarzschild chart. It is an error to claim that it is a smooth coordinate transformation *on the old chart at the horizon*; that point is outside the chart domain. It is equally an error to infer from this that no smooth horizon-crossing extension can exist. The new metric is smooth and agrees with the old one wherever both descriptions apply.

This addresses Julian's apparent allegation «Леметр подправил метрику» without speculating about his exact calculation. The mathematical operation is a coordinate rewrite followed by smooth continuation. It does not change the local geometry on their common domain.

Reference: Aarhus University general relativity notes, radial fall and Lemaître coordinates (R2).

## 7. Kruskal extension, connectedness and causality

Another independent way to see the issue is to extend the Schwarzschild spacetime using Kruskal–Szekeres null coordinates. In the right exterior set $u=t-r_*$, $v=t+r_*$ and
$$
U=-e^{-u/(2r_s)},\qquad V=e^{v/(2r_s)} .
$$
Then
$$
-UV=\left(\frac r{r_s}-1\right)e^{r/r_s},
\qquad
ds^2=-\frac{4r_s^3}{r}e^{-r/r_s}\,dU\,dV+r^2d\Omega^2 .
$$
The coefficient is finite and nonzero at $r=r_s$ (equal to $-4r_s^2/e$). The equations extend through the surfaces $U=0$ and $V=0$. The domain $UV<1$ contains the regular horizon and the relevant connected regions; the central curvature singularity occurs on $UV=1$ in the maximal extension and is not a metric point.

In the eternal maximal extension, distinguish four regions: two exterior regions, future black-hole interior and past white-hole interior. These are parts of one connected extended Lorentzian manifold. A realistic one-sided gravitational collapse spacetime is not the eternal two-exterior solution; it need not contain a white hole or second exterior region. One should not infer those physical features simply from an analytic extension.

Causal disconnection in a particular direction is different from topological disconnectedness. Formally, for the asymptotically flat setting, the black-hole region is the complement of the causal past of future null infinity, $B=\mathcal M\setminus J^-(\mathscr I^+)$; the future event horizon is its boundary $\partial J^-(\mathscr I^+)$. It describes which events can send signals to distant infinity. It neither interrupts causal evolution nor makes the adjacent manifold points discontinuous.

Time reversal of the eternal spacetime interchanges future and past horizons. Time reversing a collapse changes the physical history and the boundary/initial conditions. Time-reversal symmetry of appropriate equations does not mean each solution is invariant under time reversal.

References: Kruskal 1960 (R3); Carroll (R1).

## 8. Curvature invariants: horizon versus real singularity

The standard Schwarzschild vacuum Kretschmann scalar is
$$
K=R_{abcd}R^{abcd}
=\frac{48G^2M^2}{c^4 r^6}
=\frac{48m^2}{r^6}
=\frac{12r_s^2}{r^6}.
$$
Thus
$$
K(r_s)=\frac{12}{r_s^4}=\frac{3}{4m^4}
=\frac{3c^8}{4G^4M^4},
$$
which is finite for every $M>0$ and decreases as $M^{-4}$. It diverges at $r\to0$.

Because $K$ is a scalar constructed from the Riemann tensor, its value at a point is independent of the coordinate chart. A blow-up in some metric components, Christoffel symbols or coordinate components of curvature is insufficient to demonstrate an invariant singularity. For this solution smooth nondegenerate horizon-crossing charts give an even stronger regularity check. **Finite scalar invariants alone are not a universal proof of spacetime extendibility** in arbitrary geometries; our conclusion uses the explicit regular metric as well.

The vacuum Ricci scalar $R$ and $R_{ab}R^{ab}$ are zero for the Schwarzschild solution at $r>0$. They cannot detect its genuine central curvature pathology, which is why the Riemann-tensor invariant is the useful diagnostic here.

The proper tidal field for ordinary freely falling frames is finite at a nonzero Schwarzschild horizon. This does not assert uniformly weak tidal forces for all masses or for arbitrary highly boosted observers. No classical calculation here resolves the quantum-gravity physics at the singularity.

References: Kruskal 1960 (R3); Carroll (R1).

## 9. Smooth worldlines and finite proper time

The invariant interval along a **timelike** curve is $ds^2=-d\tau^2$ in $c=1$ units. The physical clock reading in seconds is proper length divided by $c$. A trajectory's divergent Schwarzschild coordinate time does not imply divergent proper time.

For a massive radial geodesic falling from rest at infinity, the conserved energy per unit rest mass is $E=1$. From $E=f\,dt/d\tau$ and the normalization of the four-velocity,
$$
\left(\frac{dr}{d\tau}\right)^2=E^2-f,
\qquad
\frac{dr}{d\tau}=-\sqrt{r_s/r}.
$$
Thus $dr/d\tau=-1$ at the horizon in geometrized units. This is a derivative of areal radius with respect to proper time; it is not the local speed of a massive object relative to its own frame. Its EF time derivative is also regular:
$$
\frac{dv}{d\tau}=\frac{1-\sqrt{r_s/r}}{1-r_s/r}
=\frac1{1+\sqrt{r_s/r}}\longrightarrow\frac12.
$$
From the horizon to the central singularity,
$$
\Delta\tau_{\rm length}
=\int_0^{r_s}\sqrt{\frac r{r_s}}\,dr
=\frac{2r_s}3,\qquad
\boxed{\Delta\tau_{\rm seconds}=\frac{4GM}{3c^3}.}
$$
For one solar mass this is approximately $6.57\,\mu\mathrm{s}$; for $10^6$ solar masses it is approximately $6.57\,\mathrm{s}$. This is a particular geodesic from rest at infinity, not a universal proper time for every initial condition. In the classical Schwarzschild solution, the curve reaches the true singular boundary in finite proper time.

In the exterior, $dt/d\tau=1/f$ diverges approaching the horizon. Distant observers receive increasingly redshifted, delayed signals from infall. They do not directly see a light signal emitted at or within the future horizon, but this is not a physical interruption of the infaller's motion.

An assertion that a worldline "touches itself" in a coordinate picture must identify actual spacetime events, not just overlapping points in a projected or singular chart. The usual future-directed infalling Schwarzschild geodesic is smooth at horizon crossing and does not self-intersect there. Classical GR permits other global causal structures in other solutions, so avoid asserting that no worldline can ever self-intersect in any mathematical spacetime.

An assertion that an arbitrary interval between two points on opposite sides diverges also needs a definition: proper time along which timelike curve, length along which spacelike curve, or geodesic separation? A coordinate integral is not automatically an invariant. The explicit infall and ingoing null examples give counterexamples to a universal claimed obstruction.

## 10. Two different uses of "interior Schwarzschild"

Important correction from the April numbered discussion.

### Vacuum Schwarzschild black-hole interior
The same vacuum solution considered for $0<r<r_s$ in its extension. The areal radius becomes a timelike direction in the future interior. The horizon is regular. The solution continues to a singular boundary at $r=0$.

### Schwarzschild interior solution for a fluid sphere
A different exact solution of Einstein's equations with nonzero stress-energy, used as an idealized static, uniform-density star. It is matched at the stellar radius $R$ to the exterior vacuum metric. In geometrized units, for $0\le r\le R$ and total mass $m$:
$$
ds^2=-\frac14\left[3\sqrt{1-2m/R}-\sqrt{1-2mr^2/R^3}\right]^2dt^2
+\frac{dr^2}{1-2mr^2/R^3}+r^2d\Omega^2 .
$$
The material energy density $\epsilon$ is constant and its pressure obeys
$$
p(r)=\epsilon\,\frac{\sqrt{1-2mr^2/R^3}-\sqrt{1-2m/R}}
{3\sqrt{1-2m/R}-\sqrt{1-2mr^2/R^3}} .
$$
At the center,
$$
p_c=\epsilon\frac{1-\sqrt{1-2m/R}}{3\sqrt{1-2m/R}-1}.
$$
The central pressure diverges as $2m/R\to8/9$ from below. Regular finite-pressure constant-density solutions require $R>9m/4=9r_s/8>r_s$.

Buchdahl's theorem generalizes the compactness bound $2m/R\le8/9$ under the usual static spherical, isotropic-pressure, outward-nonincreasing-density/regularity assumptions. Equality is a limiting case, not a regular finite-pressure uniform-density star. It is **not** a universal bound on all dynamical configurations, non-isotropic objects or all nonstandard models. The constant-density static idealization is also not a realistic causal equation of state for arbitrary perturbations.

Confusing the two meanings of "interior" does not expose a contradiction in the vacuum black-hole metric. Nor does the static material solution automatically describe quasars, neutron stars in general or Sgr A*.

References: Buchdahl 1959 (R4), review on the Einstein–Vlasov system (R5).

## 11. Gravitational collapse: Oppenheimer–Snyder, pressure, and limits

### Oppenheimer–Snyder (OS), 1939

Original paper: J. R. Oppenheimer and H. Snyder, *On Continued Gravitational Contraction*, Physical Review 56, 455–459, DOI 10.1103/PhysRev.56.455. Verified source R6.

The analytic example uses spherical pressureless matter (dust), modeled with a homogeneous collapsing Friedmann interior matched to a Schwarzschild vacuum exterior. Its comoving physical clocks measure a finite collapse time; a stationary distant observer using Schwarzschild time sees the collapsing surface approach its gravitational radius asymptotically, with its emissions redshifted. These are descriptions in different time parameters and of different observations. There is no logical conflict.

For an actual collapsing star, radiation, mass loss, rotation, pressure, nuclear physics and other processes can alter the outcome. The OS model is a constructive counterexample to the blanket assertion that GR makes horizon formation mathematically impossible. It is not a claim that every real stellar collapse obeys all dust-model assumptions.

### Pressure and the Chandrasekhar/OV limits

Pressure gradients can support a star against gravity. The existence of such support is a dynamical or equilibrium issue, and it has limits. In GR, pressure is itself part of the stress-energy tensor contributing to gravity.

In geometrized units the hydrostatic Tolman–Oppenheimer–Volkoff (TOV) equations for a spherically symmetric isotropic perfect fluid are
$$
\frac{d\mu}{dr}=4\pi r^2\epsilon(r),\qquad
\frac{dp}{dr}=-\frac{(\epsilon+p)(\mu+4\pi r^3p)}{r(r-2\mu)},
$$
where $\mu(r)$ is the enclosed mass parameter and $\epsilon$ the energy density; $m=\mu(R)$. The static equations already assume a static configuration. Their solutions depend on the equation of state. Increasing pressure is not an unlimited guarantee of stable equilibrium, and the TOV equations themselves are not a full dynamical collapse simulation.

The Chandrasekhar limit concerns electron-degeneracy-supported white dwarfs under its stated approximations. The Oppenheimer–Volkoff/TOV maximum mass concerns particular neutron-star equations of state and assumptions. A modern quantitative maximum neutron-star mass is equation-of-state-dependent; do not casually quote a universal number. An unstable remnant may lose mass, disrupt, transition to another equilibrium or collapse, depending on conditions. Neither limit proves collapse must always stop.

The OS dust example alone does not establish realistic collapse for arbitrary initial data. Penrose's 1965 theorem is a more general statement under specific causal, trapped-surface and energy/focusing assumptions: it implies future null geodesic incompleteness (not a proof of a particular curvature divergence or arbitrary matter behavior). Modern gravitational collapse calculations and observations supply additional physical evidence. Avoid treating any singularity theorem as an automatic proof that all stars collapse or that singularities are physically resolved.

References: Oppenheimer–Volkoff 1939 (R7), Penrose 1965 (R8), OS (R6).

### Dark matter

"Dust" in GR means pressureless idealized matter, $T^{ab}=\epsilon u^a u^b$ in geometrized units. It is a model of stress-energy, not a statement that all matter in a galaxy is ordinary dust. The existence of dark matter does not invalidate the mathematical solution. Collisionless dark matter often has an effective velocity dispersion and anisotropic stress, so a dust model cannot automatically be applied to every dark-matter halo. Conversely, dark matter does not supply a universal mechanism to halt collapse. If Julian has a quantitative claim, identify the proposed stress-energy model, initial conditions, and specific equation that contradicts a black-hole solution.

## 12. Quasars, light, and observational evidence

A future event horizon forbids a future-directed signal from inside reaching future null infinity. It does not forbid emission by hot plasma outside, gravitational lensing, accretion-flow radiation or jets launched by the exterior disk and magnetic-field system. Very bright quasars can therefore be consistent with accretion onto supermassive compact objects. A large luminosity in itself does not demonstrate that light has escaped a black-hole interior.

A photon sphere (in Schwarzschild, $r=3m=1.5r_s$) concerns unstable circular null geodesics, not a mirror at $r_s$. Light outside the hole can be strongly deflected back outward or be captured depending on its initial conditions. Those are different causal paths from an ingoing photon that crosses the future horizon.

The EHT reconstructed images of the M87 and Sgr A* systems at horizon scale (2019 and 2022). Their rings and shadows are compared with radiative-transfer/GR models. The brightness comes from matter outside, and the dark region is related to gravitational capture and lensing. The image is not a direct photograph of the horizon as a visible material surface or a measurement of a central singularity. It is strong evidence for the expected geometry of ultra-compact objects in combination with other data.

LIGO/Virgo's GW150914 gravitational-wave signal (2015, paper 2016) is consistent with a binary-black-hole inspiral, merger and remnant. Stellar orbital observations near Sgr A* independently establish a very large mass concentrated in a small region. The combination of observations strongly supports the black-hole interpretation. Logical questions about precisely proving an eternal global event horizon from finite observations, possible exotic ultracompact alternatives, and quantum gravity remain legitimate if specific models and falsifiable predictions are given. None establishes a coordinate singularity or a topological tear in classical GR.

References: EHT (R9, R10, R11); LIGO/Virgo (R12).

## 13. What was checked now, and what remains uncertain

The technical derivations in this handoff are supplemented by independently checked public scientific sources as of 2026-12-30. The original conversation record does not establish that each reference in Section 15 was previously cited. These are supplied for verification and continuation.

The accompanying Python/SymPy script checks the displayed metric transformations, block determinants, the Jacobian on the common chart domains, integration of proper time, and computes the Schwarzschild Kretschmann scalar from the Riemann components. The central-pressure expression and compactness limit are included as an analytic example, with the original Buchdahl paper and review provided. Symbolic checks verify formulas under their stated domains; they cannot by themselves settle astrophysical observations or Julian's missing specific calculations.

The main missing source is the original May DOCX «Опровержения». Request it from Alexander or open the recovered old chat in the normal ChatGPT interface if necessary. The chat-history search strings below are unusually discriminating:
- Julian Drachevsky
- Юлиан Драчевский
- Леметр подправил метрику
- разрывное преобразование координат
- мировая линия терпит там разрыв
- Опровержения

Do not claim these exact phrases reproduce the whole original argument. They were returned as short fragments from the history.

If new messages are supplied, analyze them from the exact printed equations and wording; it is possible Julian is objecting to a subtle difference between chart changes and extensions, metric signature vs causal type, or other distinct issues. Do not presume his newest argument is identical to an old one.

## 14. A concise Russian reply that captures the prior argument

Suggested wording written for the handoff (not an original transcript):

> Юлиан, рассмотрим отдельно саму математику и её физический смысл. В шварцшильдовских координатах на горизонте \(r=2GM/c^2\) компоненты метрики ведут себя сингулярно. Это действительно так. Но после явной подстановки \(v=t+r_*\) получаем ту же геометрию в общих точках и регулярную метрику Эддингтона–Финкельштейна \(ds^2=-(1-r_s/r)\,dv^2+2\,dv\,dr+r^2d\Omega^2\). Определитель её радиально-временного блока равен \(-1\), в том числе на горизонте. Поэтому горизонт не является разрывом многообразия.
>
> То же подтверждается координатами Леметра и Крускала. Инвариант Кретчманна \(48G^2M^2/(c^4r^6)\) на горизонте конечен. Геодезическая свободного падения пересекает горизонт за конечное собственное время. Если старая координата \(t\) стремится к бесконечности, из этого следует граница применимости конкретной координатной карты, а не физический разрыв мировой линии.
>
> Что касается давления, модель Оппенгеймера–Снайдера действительно использует пыль. Она показывает существование решения уравнений ОТО с образованием горизонта. Реальные звёзды сложнее, но давление само входит в тензор энергии-импульса, и у статических конфигураций существуют пределы устойчивости. Поэтому утверждение, что всякий коллапс обязательно остановится, нуждается в отдельном доказательстве.

If preparing a public reply, choose the specific paragraph(s) appropriate to the exact new comment and keep the tone focused on the mathematics.

## 15. Verified reading and primary-source links

These are new verification references added to the handoff. No claim is made that the earlier conversation contained all of them.

- **R1 — Sean M. Carroll, Lecture Notes on General Relativity (1997), Chapter 7.** Comprehensive review of Schwarzschild, regular coordinates, geodesics, causal structure, Kruskal and collapse. https://arxiv.org/abs/gr-qc/9712019 ; author's freely available notes https://preposterousuniverse.com/grnotes/ ; PDF chapter around printed pp. 182–188 https://www.astro.caltech.edu/~george/ay21/readings/carroll-gr-textbook.pdf#page=191
- **R2 — Aarhus University, general relativity course, Radial fall in the Schwarzschild field.** Explicit Lemaître coordinate formulas and infalling clocks. https://phys.au.dk/~fedorov/backup/GTR/07/note11.pdf
- **R3 — M. D. Kruskal, Maximal Extension of Schwarzschild Metric, Phys. Rev. 119, 1743 (1960).** Original paper; distinction between the regular horizon and intrinsic central singularity. https://doi.org/10.1103/PhysRev.119.1743 ; full text available at https://lilith.fisica.ufmg.br/dsoares/extn/brcs/kruskal-1960.pdf
- **R4 — H. A. Buchdahl, General Relativistic Fluid Spheres, Phys. Rev. 116, 1027 (1959).** https://doi.org/10.1103/PhysRev.116.1027
- **R5 — Håkan Andréasson, The Einstein–Vlasov System/Kinetic Theory, Living Reviews in Relativity (2011).** Review includes Buchdahl bound and its assumptions of isotropic solutions with nonincreasing density. https://doi.org/10.12942/lrr-2011-4 ; https://link.springer.com/article/10.12942/lrr-2011-4
- **R6 — J. R. Oppenheimer and H. Snyder, On Continued Gravitational Contraction, Phys. Rev. 56, 455 (1939).** https://doi.org/10.1103/PhysRev.56.455 ; https://journals.aps.org/pr/abstract/10.1103/PhysRev.56.455 . The abstract itself explicitly distinguishes finite comoving collapse time and the asymptotic appearance to an external observer.
- **R7 — J. R. Oppenheimer and G. M. Volkoff, On Massive Neutron Cores, Phys. Rev. 55, 374 (1939).** https://doi.org/10.1103/PhysRev.55.374 . Historical model of relativistic stellar equilibrium and its limitations; don't use the original ideal neutron-gas mass limit as a modern universal value.
- **R8 — R. Penrose, Gravitational Collapse and Space-Time Singularities, Phys. Rev. Lett. 14, 57 (1965).** https://doi.org/10.1103/PhysRevLett.14.57
- **R9 — EHT Collaboration, first M87 image, April 10, 2019.** https://eventhorizontelescope.org/press-release-april-10-2019-astronomers-capture-first-image-black-hole
- **R10 — EHT FAQ, what the radio image actually shows.** https://eventhorizontelescope.org/faq
- **R11 — EHT Collaboration, First Sagittarius A* Event Horizon Telescope Results. I. The Shadow of the Supermassive Black Hole in the Center of the Milky Way (2022).** https://doi.org/10.3847/2041-8213/ac6674 ; https://eventhorizontelescope.org/blog/astronomers-reveal-first-image-black-hole-heart-our-galaxy
- **R12 — B. P. Abbott et al. (LIGO Scientific Collaboration and Virgo Collaboration), Observation of Gravitational Waves from a Binary Black Hole Merger (2016).** https://arxiv.org/abs/1602.03837

## 16. Resume in Codex

Open this file as context at the start of the new session. The compact instruction below can be pasted as the first user message:

> Read Black-Holes-Julian-Drachevsky-Full-Context.md and Black-Holes-Julian-Drachevsky-Source-Record.md. This continues my April–May 2026 discussion with Julian Drachevsky about black holes, coordinate singularities, causality and collapse. Use the recovered prior context, but do not assume that reconstructed paraphrases are Julian's exact words. I will provide his new messages or original documents. Verify every mathematical claim strictly, reproduce any questionable derivation, consult primary sources where needed, and prepare clear, concise replies in Russian when requested. The symbolic checks can be run with python3 black_holes_metric_checks.py.

**End of context.**
