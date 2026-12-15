#!/usr/bin/env python3
"""Erzeugt content/.source-manifest.json aus dem aktuellen Inhalt von materials/.

Lauf:  python3 tools/source_manifest.py
Das Skript ist bewusst deterministisch (sortierte Dateiliste, keine Zeitstempel
pro Datei) und kann bei jedem Update-Lauf erneut ausgefuehrt werden, um
Aenderungen im materials/-Submodule zu erkennen (Vergleich mit dem alten Stand).
"""

import hashlib
import json
import os
import subprocess
import sys
from datetime import datetime, timezone

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MATERIALS = os.path.join(REPO, "materials")
OUT = os.path.join(REPO, "content", ".source-manifest.json")

# Klassifikation: Pfad-Muster ( relativ zu materials/ ) -> Rolle.
# Die Order ist frei und wird bei jedem Lauf neu entdeckt; diese Zuordnung
# beschreibt nur die Bedeutung fuer den Build.
def classify(rel: str) -> tuple[str, bool, str]:
    """Gibt (role, consumed, consumed_as) zurueck."""
    if rel.startswith("Skript/Betriebssysteme/"):
        name = os.path.basename(rel)
        if name.startswith("0") and name[1].isdigit() and name != "00_book.tex":
            if name == "00_vorwort.tex":
                return ("preface", True, "index page intro section")
            return ("chapter-text", True, "primary text source")
        if name == "00_book.tex":
            return ("book-structure", True, "chapter order and layout reference")
        if name == "quellen.bib":
            return ("references", True, "citation sources")
        if name == "appendix.tex":
            return ("appendix", True, "appendix lessons (partially complete)")
        if name in ("deckblatt.tex", "dedication.tex", "acknowledgement.tex",
                    "glossary.tex", "hyphenation.tex"):
            return ("formatting", False, "print formatting only")
    if rel.startswith("03_Vorlesung/"):
        return ("lecture-slides", False, "not yet converted; LaTeX script is primary source")
    if rel.startswith("04_Seminar/"):
        if rel.endswith(".tex"):
            return ("seminar-slide-source", False, "beamer sources, superseded by compiled pptx")
        return ("seminar-slides", False, "not yet converted")
    return ("unknown", False, "")


def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def submodule_info() -> dict:
    info = {"path": "materials"}
    try:
        commit = subprocess.check_output(
            ["git", "-C", MATERIALS, "rev-parse", "HEAD"], text=True).strip()
        info["commit"] = commit
    except subprocess.CalledProcessError:
        info["commit"] = None
    try:
        url = subprocess.check_output(
            ["git", "-C", MATERIALS, "config", "--get", "remote.origin.url"],
            text=True).strip()
        info["remote"] = url
    except subprocess.CalledProcessError:
        info["remote"] = None
    return info


def main() -> int:
    if not os.path.isdir(MATERIALS):
        print("materials/ fehlt — Submodule nicht initialisiert?", file=sys.stderr)
        return 1

    files = []
    for root, dirs, names in os.walk(MATERIALS):
        dirs[:] = [d for d in dirs if d != ".git"]
        for name in sorted(names):
            if name == ".git":  # im Submodule eine gitlink-Datei, kein Material
                continue
            full = os.path.join(root, name)
            rel = os.path.relpath(full, MATERIALS)
            role, consumed, consumed_as = classify(rel)
            ext = os.path.splitext(name)[1].lower().lstrip(".")
            files.append({
                "path": rel,
                "kind": ext or "none",
                "bytes": os.path.getsize(full),
                "sha256": sha256(full),
                "role": role,
                "consumed": consumed,
                "consumed_as": consumed_as,
            })
    files.sort(key=lambda f: f["path"])

    manifest = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "submodule": submodule_info(),
        "layout_notes": (
            "Freie Struktur, bei jedem Lauf neu entdeckt. Top-Level: "
            "03_Vorlesung (Vorlesungs-Folien pptx), 04_Seminar (Seminar-Folien + "
            "beamer-Quellen), Skript/Betriebssysteme (LaTeX-Quelltext des Skripts, "
            "primaere Textquelle). Kein images/-Ordner im Submodule, obwohl die "
            "tex-Dateien Bilder darunter referenzieren."
        ),
        "files": files,
    }

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"manifest geschrieben: {OUT} ({len(files)} Dateien)")
    return 0


if __name__ == "__main__":
    sys.exit(main())