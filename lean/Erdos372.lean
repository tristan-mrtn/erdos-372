import Erdos372.Reduction
import Erdos372.Mertens
import Erdos372.Character
import Erdos372.MertensMod8
import Erdos372.Roots
import Erdos372.Sieve
import Erdos372.ChebyshevStep
import Erdos372.Blocks
import Erdos372.Density

/-!
# Erdős problem #372

Entry point of the library. The proof is written up, section by section, in the article
`docs/erdos-372.pdf`.

## References

The statement `Erdos372.erdos_372` comes from Formal Conjectures:

* The Formal Conjectures Authors,
  [*The Formal Conjectures Repository*](https://github.com/google-deepmind/formal-conjectures),
  2025;
* M. Firsching, P. Lezeau, S. Mercuri, M. Z. Horváth, Y. Dillies, C. Sönne, E. Wieser,
  F. Zhang, T. Hubert, B. Agüera y Arcas and P. Kohli, *Formal Conjectures: An Open and
  Evolving Benchmark for Verified Discovery in Mathematics*, 2026,
  [arXiv:2605.13171](https://arxiv.org/abs/2605.13171v1).

BibTeX entries for these and the other references of the article: `docs/erdos-372.bib`.
-/
