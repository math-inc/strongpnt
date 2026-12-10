#!/usr/bin/env python3
"""Ensure the attributed copies differ from the locked upstream only in imports."""

import json
from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parents[1]
REV = "47f29a1e5a4fe1daf5c3f8c5fc8408626e95fda5"
manifest = json.loads((ROOT / "lake-manifest.json").read_text(encoding="utf-8"))
package = next(p for p in manifest["packages"] if p["name"] == "PrimeNumberTheoremAnd")
if package["rev"] != REV:
    raise RuntimeError("Review the attributed copies when updating PrimeNumberTheoremAnd")
upstream = ROOT / manifest["packagesDir"] / "PrimeNumberTheoremAnd"


def source(path):
    return subprocess.check_output(
        ["git", "-C", str(upstream), "show", f"{REV}:{path}"], encoding="utf-8"
    )


wiener = source("PrimeNumberTheoremAnd/Wiener.lean")
wiener_imports = "\n".join(
    line for line in wiener.split("set_option", 1)[0].splitlines()
    if line.startswith("import ")
) + "\n"

for name in ("PerronFormula", "MellinCalculus", "ZetaBounds"):
    expected = source(f"PrimeNumberTheoremAnd/{name}.lean")
    expected = expected.replace(
        "import PrimeNumberTheoremAnd.Wiener\n",
        wiener_imports,
    )
    for module in ("PerronFormula", "MellinCalculus"):
        expected = expected.replace(
            f"import PrimeNumberTheoremAnd.{module}\n",
            f"import StrongPNT.Upstream.{module}\n",
        )
    if name == "MellinCalculus":
        expected = expected.replace(
            "import StrongPNT.Upstream.PerronFormula\n",
            "import StrongPNT.Upstream.PerronFormula\nimport StrongPNT.Upstream.SmoothUrysohn\n",
        )
    local = (ROOT / "StrongPNT/Upstream" / f"{name}.lean").read_text(encoding="utf-8")
    notice, body = local.split("-/\n", 1)
    if REV not in notice or "Apache-2.0" not in notice or "Modified" not in notice:
        raise RuntimeError(f"Missing provenance/change notice in {name}")
    if body != expected:
        raise RuntimeError(f"Unexpected changes to upstream declarations or proofs in {name}")
    print(f"{name}: only the documented imports changed")

start = wiener.index("lemma smooth_urysohn_support_Ioo")
end = wiener.index("\n\n/-%%", start)
expected_lemma = wiener[start:end].strip()
local = (ROOT / "StrongPNT/Upstream/SmoothUrysohn.lean").read_text(encoding="utf-8")
if REV not in local or "Apache-2.0" not in local:
    raise RuntimeError("Missing provenance in the extracted smooth Urysohn lemma")
if local[local.index("lemma smooth_urysohn_support_Ioo"):].strip() != expected_lemma:
    raise RuntimeError("The extracted smooth Urysohn statement or proof changed")
print("Smooth Urysohn lemma: statement and proof unchanged")

if (ROOT / "LICENSES/Apache-2.0.txt").read_text(encoding="utf-8") != source("LICENSE"):
    raise RuntimeError("The preserved upstream license differs from the pinned source")
print("Upstream license preserved")
