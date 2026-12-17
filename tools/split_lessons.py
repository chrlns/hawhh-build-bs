#!/usr/bin/env python3
"""Einmal-Migration (2026-12-15, Dozenten-Auftrag): Lektionen in kleinere,
durchnummerierte Unterseiten aufteilen.

Regeln:
- Zielgroesse: max. MAX_WORDS Woerter pro Seite (nur bei ueberschrittigen
  Lektionen; Aufteilung ausschliesslich an Ueberschriften H2/H3, bei
  weiterhinueberschrittenen Abschnitten zusaetzlich an H4).
- Der einleitende Text vor der ersten Ueberschrift bleibt bei Teil 1.
- Teil 1 behaelt den Originaltitel der Lektion; spatere Teile erhalten den
  Titel ihrer ersten Abschnittsueberschrift.
- Lektionen werden im Kapitel neu durchnummeriert (01-01, 01-02, ...).
- Frontmatter-Keys title/chapter/lesson/order werden gesetzt; der uebrige
  Inhalt bleibt wortgleich (nur Ueberschriftenebenen unveraendert).

Das Skript ist bewusst einmalig; es ist-idempotent-nur-vor-der-Migration
(sichere den alten Stand per Git).
"""
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(REPO, "content", "de")
MAX_WORDS = 450

HEAD_RE = re.compile(r"^(#{2,4})\s+(.*)$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")


def slugify(text):
    repl = {"ä": "ae", "ö": "oe", "ü": "ue", "ß": "ss",
            "Ä": "ae", "Ö": "oe", "Ü": "ue"}
    text = "".join(repl.get(c, c) for c in text)
    text = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return text


def parse_frontmatter(text):
    if not text.startswith("---"):
        return None, text
    end = text.find("\n---", 3)
    if end == -1:
        return None, text
    fm = {}
    for line in text[3:end].splitlines():
        if ":" in line:
            key, val = line.split(":", 1)
            fm[key.strip()] = val.strip()
    return fm, text[end + 4:].lstrip("\n")


def split_atoms(lines, levels):
    """Zerlege Zeilen an Ueberschriften dergebenen Levels in Atome.

    Ein Atom = (title|None, lines). Text vor der ersten Ueberschrift ist ein
    Atom mit title=None. Ueberschriften hoeherer Ebene (kleinere Zahl als das
    maximale erlaubte) schliessen das aktuelle Atom ab; tiefere bleiben
    enthalten (werden beim rekursiven Aufruf spaeter beruecksichtigt).
    """
    max_level = max(levels)
    atoms = []
    cur_title = None
    cur = []
    in_fence = False
    for line in lines:
        if FENCE_RE.match(line):
            in_fence = not in_fence
            cur.append(line)
            continue
        m = None if in_fence else HEAD_RE.match(line)
        if m and len(m.group(1)) in levels:
            if cur or cur_title is not None:
                atoms.append((cur_title, cur))
            cur_title = m.group(2).strip()
            cur = [line]
        else:
            cur.append(line)
    if cur or cur_title is not None:
        atoms.append((cur_title, cur))
    return atoms


def atom_words(atom):
    title, lines = atom
    text = "\n".join(lines)
    if title:
        text += "\n" + title
    return len(text.split())


def split_lesson(body, lesson_title):
    """Gib Liste von (title, body_lines) zurueck; <= MAX_WORDS wenn moechlich."""
    if isinstance(body, str):
        body = body.splitlines()
    total = len("\n".join(body).split())
    if total <= MAX_WORDS:
        return [(lesson_title, body)]

    # Trennebenen: H3 bevorzugen (H2 ist oft eine Wrap-Person wie
    # "## Überblick" und soll keine eigene Seite erzeugen); ohne H3 an H2.
    text = "\n".join(body)
    if re.search(r"^###\s", text, re.M):
        levels = [3]
    elif re.search(r"^##\s", text, re.M):
        levels = [2]
    else:
        return [(lesson_title, body)]

    # Ebene 1: an den Trennebenen teilen; zu grosse Atome zusaetzlich an H4.
    atoms = []
    for title, lines in split_atoms(body, levels):
        if atom_words((title, lines)) > MAX_WORDS:
            sub = split_atoms(lines, [4])
            # H4-Atom enthaelt die H2/H3-Zeile am Anfang; Titel uebernehmen.
            for j, (st, slines) in enumerate(sub):
                if j == 0 and title and st is None:
                    atoms.append((title, slines))
                elif j == 0:
                    atoms.append((title, slines))
                else:
                    atoms.append((st, slines))
        else:
            atoms.append((title, lines))

    # Greedy-Packing: Seiten bis MAX_WORDS fuellen, Atom nicht aufteilen.
    parts = []  # (title|None, lines)
    cur_title = None
    cur_lines = []
    cur_words = 0
    for title, lines in atoms:
        w = atom_words((title, lines))
        if cur_lines and cur_words + w > MAX_WORDS:
            parts.append((cur_title, cur_lines))
            cur_title = None if title is None else title
            cur_lines = list(lines)
            cur_words = w
        else:
            if not cur_lines and title is not None and cur_title is None:
                cur_title = title
            cur_lines.extend(lines)
            cur_words += w
    if cur_lines:
        parts.append((cur_title, cur_lines))

    # Titel zuweisen: Teil 1 = immer Originaltitel der Lektion; spaetere
    # Teile = Titel ihrer ersten Abschnittsueberschrift.
    result = []
    for idx, (title, lines) in enumerate(parts):
        if idx == 0 or title is None:
            result.append((lesson_title, lines))
        else:
            result.append((title, lines))
    return result


DEF_RE = re.compile(r"^\[\^(\w+)\]:\s.*$")


def redistribute_footnotes(parts):
    """Fußnoten-Definitionen einer geteilten Lektion neu verteilen: jede
    Teil-Seite erhaelt am Ende genau die Definitionen der Fußnoten, die sie
    selbst referenziert (build.py nummeriert pro Seite)."""
    defs = {}
    stripped = []
    for title, lines in parts:
        kept = []
        for line in lines:
            m = DEF_RE.match(line)
            if m:
                defs.setdefault(m.group(1), line)
            else:
                kept.append(line)
        stripped.append([title, kept])
    if not defs:
        return [(t, l) for t, l in stripped]
    for _title, kept in stripped:
        text = "\n".join(kept)
        order = []
        for m in re.finditer(r"\[\^(\w+)\](?!:)", text):
            k = m.group(1)
            if k in defs and k not in order:
                order.append(k)
        if order:
            kept.append("")
            kept.extend(defs[k] for k in order)
    return [(t, l) for t, l in stripped]


def main():
    import json
    cfg = json.loads(open(os.path.join(REPO, "site-config.json"),
                          encoding="utf-8").read())
    changed = []
    for chap_id in cfg["chapter_order"]:
        lessons_dir = os.path.join(CONTENT, chap_id, "lessons")
        if not os.path.isdir(lessons_dir):
            continue
        lessons = []
        for fname in sorted(os.listdir(lessons_dir)):
            if not fname.endswith(".md"):
                continue
            path = os.path.join(lessons_dir, fname)
            fm, body = parse_frontmatter(open(path, encoding="utf-8").read())
            if fm is None:
                print(f"SKIP (kein Frontmatter): {path}", file=sys.stderr)
                continue
            lessons.append({"path": path, "fm": fm, "body": body})

        new_files = []
        seq = 0
        used_slugs = set()
        for les in lessons:
            parts = split_lesson(les["body"], les["fm"].get("title", ""))
            if len(parts) > 1:
                parts = redistribute_footnotes(parts)
            for title, lines in parts:
                seq += 1
                # Erste Teil-Seite einer geteilten Lektion: Original-Slug-Ende
                # uebernehmen, damit die URL sprechend bleibt.
                if title == les["fm"].get("title") and les["fm"].get("lesson"):
                    old_lesson = les["fm"]["lesson"]  # z.B. 01-01-was-ist-...
                    slug_end = old_lesson.split("-", 2)[-1]
                else:
                    slug_end = slugify(title)
                slug = slug_end
                base = f"{chap_id.split('-')[0]}-{seq:02d}-{slug}"
                # Kollisionen vermeiden
                cand = base
                k = 2
                while cand in used_slugs:
                    cand = f"{base}-{k}"
                    k += 1
                base = cand
                used_slugs.add(base)
                fm_text = (f"---\ntitle: {title}\nchapter: {chap_id}\n"
                           f"lesson: {base}\norder: {seq}\n---\n")
                new_files.append((base, fm_text + "\n".join(lines).rstrip() + "\n"))

        # Alte Dateien entfernen, neue schreiben
        for les in lessons:
            os.remove(les["path"])
        for base, text in new_files:
            out = os.path.join(lessons_dir, base + ".md")
            with open(out, "w", encoding="utf-8") as f:
                f.write(text)
        if len(new_files) != len(lessons):
            changed.append((chap_id, len(lessons), len(new_files)))
    for chap_id, old, new in changed:
        print(f"{chap_id}: {old} -> {new} Lektionen")
    print("Fertig.")


if __name__ == "__main__":
    main()