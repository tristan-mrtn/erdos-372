# Literature (checked on 7 December 2026)

## Status
- Community database teorth/erdosproblems (updated on 6 Dec. 2026): `informal_status: proved`, `formal_status: unformalized`. No recognized Lean proof.
- formal-conjectures (commit 599cfdf, 7 Dec. 2026): `@[category research solved]`, proof left as `sorry`.
- Risk: a GitHub code search returns files named `proofs/Erdos372.erdos_372.lean` in repositories whose name is not visible from our session. To be checked by hand before any announcement.

## References
- **Erdős, Pomerance (1978)**, *On the largest prime factors of n and n+1*, Aequationes Math. 17, 311-321. They ask the question, and prove the increasing pattern with n = p^(2^m) − 1.
- **Balog (2001)**, Studia Sci. Math. Hungar. 38, 45-50 (DOI 10.1556/sscmath.38.2001.1-4.3): infinitely many solutions, at least of the order of √x up to x, with n of the form m² − 2 (sieve methods).
- **Tao, Teräväinen (2019)**, *Value patterns of multiplicative functions and related sequences*, arXiv:1904.05096: positive density results.
- **Kim (2020)**, *Two remarks on the largest prime factors of n and n+1*, J. Integer Sequences 23. A half-page alternative proof that relies on the Maynard-Tao theorem (Polymath8b): among 50 admissible linear forms, two are prime for infinitely many r.
- **Maynard (2016)**, *Dense clusters of primes in subsets*, Compositio Math. 152, 1517-1554 (arXiv:1405.2593). Its theorem 3.1 allows linear forms with different slopes; it was the basis of the conditional proof of Track A (#3 to #6, removed in cleanup PR 1). Kim cites D.H.J. Polymath, *Variants of the Selberg sieve, and bounded intervals containing many primes* (arXiv:1407.4897), where DHL[50,2] is proved for translates n + h_i only.
