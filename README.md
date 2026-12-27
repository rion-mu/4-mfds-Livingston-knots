# Computational supplement

**Pairwise non-diffeomorphic contractible 4-manifolds arising from Livingston's knots**  
Rion Arai

The three scripts correspond to Appendix A.1–A.3 of the paper. The commands
below follow Appendix A.4.

These scripts support the comparison of integer fillings of the exteriors
$E_K$ and $E_J$ of Livingston's knots in $S^1 \times S^2$. The fillings
$M_n = E_K(n,1)$ and $N_m = E_J(m,1)$ are the boundaries of the corresponding
contractible 4-manifolds.

## Reproduce the computations

Use **SageMath 10.10** with **SnapPy 3.3.2** in the same Python environment.
The scripts check the SnapPy version and require Python assertions.
Run Python without the `-O` or `-OO` option. Keep the
three Python scripts and both triangulation files in the same directory.

Activate your SageMath environment and run these commands in Bash from the
repository root. The SHA-256 manifest covers the three scripts and both
triangulation files.

```bash
unset PYTHONOPTIMIZE
sha256sum -c SHA256SUMS.txt &&
python verify_topology.py &&
python verify_geometry.py &&
python verify_finite_quotients.py
```

Each script prints a final status line. A complete run includes all three.

```text
ALL MARKED EXTERIOR CHECKS PASSED
ALL GEOMETRY CHECKS PASSED
ALL FINITE QUOTIENT CHECKS PASSED
```

If a search fails, the corresponding check remains inconclusive.

## What the scripts verify

1. **Marked exteriors.** [verify_topology.py](verify_topology.py) reads the
   planar diagram code `FIRST`. It fills component 1 along $(0,1)$ to obtain
   $E_K$ and component 0 along $(0,1)$ to obtain $E_J$. It checks for
   combinatorial isomorphisms to the triangulations in
   [Livingston_EK.tri](Livingston_EK.tri) and [Livingston_EJ.tri](Livingston_EJ.tri)
   that preserve the peripheral bases. The longitude is the preferred
   longitude of the corresponding link component in $S^3$.
2. **Hyperbolicity and volume.** [verify_geometry.py](verify_geometry.py)
   checks that every integer slope of maximal cusp length at most the
   indicated bound lies in the corresponding range below. It certifies
   hyperbolicity and bounds the volumes of $\operatorname{int}(E_K)$,
   $\operatorname{int}(E_J)$ and all 64 fillings, including $M_{-2}$ and $N_0$.
3. **Finite quotients.** [verify_finite_quotients.py](verify_finite_quotients.py)
   checks that $\pi_1(M_{-2})$ surjects onto $Q=\mathrm{PSL}(2,7)$ and
   $\pi_1(E_J)$ does not. Since $\pi_1(N_m)$ is a quotient of $\pi_1(E_J)$,
   this distinguishes $M_{-2}$ from every $N_m$.

| Exterior | Length bound | Integer coefficients checked | Fillings |
| --- | ---: | --- | ---: |
| $E_K$ | 16 | $-6 \le n \le 7$ | 14 |
| $E_J$ | 39 | $-27 \le m \le 22$ | 50 |

## Reading the output

Compare the two exterior intervals with the exterior bounds in Section 2 and the filling intervals
with the tables for $M_n$ and $N_m$ in the paper. The script prints fractions
with denominator $10^6$, so, for example, `6127917/1000000` means $6.127917$.

The geometry script calculates each reported interval directly from a verified
enclosure $[L,U]$. It sets $k=\lfloor 10^6 L\rfloor$ and prints an interval
only when the following strict containment holds.

$$
0 < \frac{k}{10^6} < L \le U < \frac{k+1}{10^6}.
$$

If the enclosure touches or crosses a grid boundary, the script increases the
precision from 100 to 200 and then to 400 bits as needed. For a given volume,
at most one integer $k$ can satisfy this condition. The calculation uses no
preassigned volume table.

The finite quotient script reports the number of epimorphism orbits under
postcomposition by automorphisms of $Q$. The expected output is
`Epimorphism orbits: M_-2 = 1 EJ = 0`. The proof uses only positivity for
$M_{-2}$ and zero for $E_J$.

## Scope of the computation

Check the transcription of the diagram, the component correspondence and
the framings against Livingston's Figure 1 (*Houston Journal of Mathematics*
**11** (1985), 523–533, p. 525). The paper treats the zero framings and the
longer slopes, applies the Futer–Kalfagianni–Purcell bounds and compares the
volume intervals. These steps are outside the automated checks.

## License

The three Python scripts carry the [MIT License](LICENSE).
