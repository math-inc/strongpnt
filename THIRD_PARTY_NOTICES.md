# Third-party attribution

This project adapts and imports work from
[PrimeNumberTheoremAnd](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd),
at revision `47f29a1e5a4fe1daf5c3f8c5fc8408626e95fda5`.
That revision includes the Apache License, Version 2.0. A verbatim copy is
provided in [LICENSES/Apache-2.0.txt](LICENSES/Apache-2.0.txt).

The adapted StrongPNT modules identified in the README are:

- `StrongPNT/PNT5_Strong.lean`, based on the upstream Medium PNT development.
- `StrongPNT/Z0.lean`, using the upstream zeta-function estimates.
- `StrongPNT/ZetaZeroFree.lean`, using the upstream complex-analysis infrastructure.

These modules contain modifications made for the StrongPNT development; they
are not verbatim upstream copies. Attribution to the upstream project and any
applicable source notices must be retained when redistributing its material.

`StrongPNT/Upstream/PerronFormula.lean`, `MellinCalculus.lean`, and
`ZetaBounds.lean` are copies of the corresponding modules from that revision.
They retain the upstream declarations and proofs. The imports were modified
to use the local copies and to replace the unused `Wiener` import with the
modules imported by `Wiener`. Each copied file records this change.
`StrongPNT/Upstream/SmoothUrysohn.lean` extracts the fully proved
`smooth_urysohn_support_Ioo` lemma from the same revision of `Wiener.lean`,
preserving its statement and proof so that MellinCalculus can use it without
importing the unfinished Wiener declarations.

Mathlib and the other Lake dependencies retain their own licenses and notices.
This notice records upstream provenance; it does not grant a license to
StrongPNT's original contributions. See the licensing status in the README.
