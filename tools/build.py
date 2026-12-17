#!/usr/bin/env python3
"""Statischer Build: content/ -> site/.

Lauf:  python3 tools/build.py [--force]

Regeln (siehe AGENTS.md):
- Keine externen Abhaengigkeiten; Ausgabe ist reines Vanilla-HTML/CSS/JS.
- Deterministisch: gleiche Eingaben -> byte-identische Ausgaben (keine
  Zeitstempel im Output).
- Schutz gegen Verlust manueller Dozenten-Edits (AGENTS.md §9.2): wenn site/
  uncommierte Aenderungen enthaelt, bricht der Build ab, sofern nicht --force
  gesetzt ist. Unbekannte Dateien in site/ werden nie geloescht.
- Quizdaten werden inline in die Seiten eingebettet (kein fetch), damit die
  Site auch per file:// und ohne Netz funktioniert.
"""

import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(REPO, "content")
SITE = os.path.join(REPO, "site")
MATERIALS = os.path.join(REPO, "materials")


# --------------------------------------------------------------------------
# Hilfsfunktionen
# --------------------------------------------------------------------------

def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def esc(text):
    return html.escape(text, quote=False)


def slugify(text):
    """Vereinfachter Slug fuer Dateinamen (Umlaute expansiv)."""
    repl = {"ä": "ae", "ö": "oe", "ü": "ue", "ß": "ss",
            "Ä": "ae", "Ö": "oe", "Ü": "ue"}
    text = "".join(repl.get(c, c) for c in text)
    text = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return text


# --------------------------------------------------------------------------
# Mini-Markdown-Parser (Subset, siehe AGENTS.md §5)
# --------------------------------------------------------------------------

ATTR_RE = re.compile(r'(\w+)="([^"]*)"')
# Selbschliessende Marker koennen mit abschliessendem ::: auf derselben Zeile
# stehen (:::image{...}:::) oder mit separater ::: -Zeile geschlossen werden.
MARKER_RE = re.compile(r"^:::(\w+)\{([^}]*)\}(:::)?\s*$")
INLINE_CODE_RE = re.compile(r"`([^`]+)`")
LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
BOLD_RE = re.compile(r"\*\*([^*]+)\*\*")
ITAL_RE = re.compile(r"(?<!\*)\*([^*\n]+)\*(?!\*)")
FOOTREF_RE = re.compile(r"\[\^(\w+)\]")
MATH_RE = re.compile(r"(\$[^$\n]+\$)")
LIST_ITEM_RE = re.compile(r"^(\s*)([-*]|\d+[.)])\s+(.*)$")

GREEK = {
    r"\alpha": "α", r"\beta": "β", r"\gamma": "γ", r"\delta": "δ",
    r"\epsilon": "ε", r"\zeta": "ζ", r"\eta": "η", r"\theta": "θ",
    r"\lambda": "λ", r"\mu": "μ", r"\nu": "ν", r"\xi": "ξ",
    r"\pi": "π", r"\rho": "ρ", r"\sigma": "σ", r"\tau": "τ",
    r"\phi": "φ", r"\chi": "χ", r"\psi": "ψ", r"\omega": "ω",
    r"\Delta": "Δ", r"\Sigma": "Σ", r"\Omega": "Ω",
    r"\times": "×", r"\cdot": "·", r"\leq": "≤", r"\geq": "≥",
    r"\neq": "≠", r"\approx": "≈", r"\infty": "∞",
    r"\rightarrow": "→", r"\gets": "←",
    r"\land": "∧", r"\lor": "∨", r"\neg": "¬",
    r"\forall": "∀", r"\exists": "∃", r"\mod": "mod ",
}


def render_math(tex):
    """Minimal-Mathematik ohne externe Bibliothek."""
    s = tex.strip()
    if s.startswith("$$") and s.endswith("$$"):
        s = s[2:-2]
    else:
        s = s.strip("$")
    s = re.sub(r"\\text(?:tt|bf|it)\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\text\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\^\{([^{}]*)\}", r"<sup>\1</sup>", s)
    s = re.sub(r"_\{([^{}]*)\}", r"<sub>\1</sub>", s)
    s = re.sub(r"\^(\w)", r"<sup>\1</sup>", s)
    s = re.sub(r"_(\w)", r"<sub>\1</sub>", s)
    s = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}",
               r'<span class="frac"><span class="frac-num">\1</span>'
               r'<span class="frac-den">\2</span></span>', s)
    for cmd, ch in GREEK.items():
        s = s.replace(cmd, ch)
    s = s.replace("\\", "")
    s = re.sub(r"\s+", " ", s).strip()
    return s


def footref(key, ctx):
    if key not in ctx["footnotes"]:
        ctx["footnotes"][key] = len(ctx["footnotes"]) + 1
    idx = ctx["footnotes"][key]
    return (f'<sup class="footref" id="fnref-{esc(key)}">'
            f'<a href="#fn-{esc(key)}">{idx}</a></sup>')


def inline(text, ctx):
    """Inline-Markup -> HTML. Code-Spans werden zuerst geschützt."""
    codes = []

    def stash(m):
        codes.append(m.group(1))
        return f"\x00{len(codes) - 1}\x00"

    text = INLINE_CODE_RE.sub(stash, text)
    text = esc(text)
    text = MATH_RE.sub(lambda m: render_math(m.group(0)), text)
    text = FOOTREF_RE.sub(lambda m: footref(m.group(1), ctx), text)
    text = LINK_RE.sub(r'<a href="\2">\1</a>', text)
    text = BOLD_RE.sub(r"<strong>\1</strong>", text)
    text = ITAL_RE.sub(r"<em>\1</em>", text)
    for i, code in enumerate(codes):
        text = text.replace(f"\x00{i}\x00", f"<code>{esc(code)}</code>")
    return text


def parse_attrs(spec):
    return dict(ATTR_RE.findall(spec))


def is_block_start(line):
    s = line.strip()
    return (not s or s.startswith((":::", "```", "#", ">", "|", "---", "$$"))
            or LIST_ITEM_RE.match(line)
            or re.match(r"^\[\^\w+\]:", s))


# --------------------------------------------------------------------------
# Blockparser
# --------------------------------------------------------------------------

def render_blocks(lines, ctx):
    out = []
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        if stripped in ("---", "***", "___"):
            out.append("<hr>")
            i += 1
            continue

        # Display-Mathematik $$ ... $$ (ein- oder mehrzeilig)
        if stripped.startswith("$$"):
            if stripped.endswith("$$") and len(stripped) > 4:
                out.append('<div class="math-display">'
                           + render_math(stripped) + "</div>")
                i += 1
                continue
            buf = [stripped[2:]]
            i += 1
            while i < n and not lines[i].strip().endswith("$$"):
                buf.append(lines[i])
                i += 1
            if i < n:
                buf.append(lines[i].strip()[:-2])
                i += 1
            out.append('<div class="math-display">'
                       + render_math("$$ " + " ".join(buf) + " $$")
                       + "</div>")
            continue

        m = MARKER_RE.match(stripped)
        if m:
            name, attrs = m.group(1), parse_attrs(m.group(2))
            if m.group(3):  # selbschliessend (:::name{...}:::)
                out.append(render_component(name, attrs, [], ctx))
                i += 1
                continue
            body, i = collect_marker_block(lines, i + 1)
            out.append(render_component(name, attrs, body, ctx))
            continue

        if stripped.startswith("```"):
            lang = stripped[3:].strip()
            buf = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            cls = f' class="language-{esc(lang)}"' if lang else ""
            out.append(f"<pre><code{cls}>{esc(chr(10).join(buf))}</code></pre>")
            continue

        hm = re.match(r"^(#{2,4})\s+(.*)$", stripped)
        if hm:
            level = len(hm.group(1))
            text = hm.group(2).strip()
            anchor = slugify(re.sub(r"[*`]", "", text))
            out.append(f'<h{level} id="{anchor}">{inline(text, ctx)}</h{level}>')
            i += 1
            continue

        if stripped.startswith(">"):
            buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            out.append("<blockquote>" + render_blocks(buf, ctx) + "</blockquote>")
            continue

        if (stripped.startswith("|") and i + 1 < n
                and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1])):
            rows, i = collect_table(lines, i)
            out.append(render_table(rows, ctx))
            continue

        if LIST_ITEM_RE.match(line):
            html_str, i = collect_list(lines, i, ctx)
            out.append(html_str)
            continue

        fm = re.match(r"^\[\^(\w+)\]:\s*(.*)$", stripped)
        if fm:
            key, text = fm.group(1), fm.group(2)
            i += 1
            while i < n and lines[i].startswith(("    ", "\t")) and lines[i].strip():
                text += " " + lines[i].strip()
                i += 1
            ctx["footnote_defs"].setdefault(key, text)
            continue

        buf = [line]
        i += 1
        while i < n and not is_block_start(lines[i]):
            buf.append(lines[i])
            i += 1
        text = " ".join(s.strip() for s in buf)
        out.append(f"<p>{inline(text, ctx)}</p>")

    return "\n".join(out)


def collect_marker_block(lines, start):
    buf = []
    i = start
    depth = 1
    while i < len(lines):
        s = lines[i].strip()
        mm = MARKER_RE.match(s)
        if mm and not mm.group(3):
            depth += 1  # verschachteltes Marker-Öffnung (ohne Selbschluss)
        elif mm and mm.group(3):
            pass  # selbschliessender Marker im Inneren: wirkt nicht auf die Tiefe
        elif s == ":::":
            depth -= 1
            if depth == 0:
                return buf, i + 1
        buf.append(lines[i])
        i += 1
    return buf, i


def collect_table(lines, start):
    i = start
    header = [c.strip() for c in lines[i].strip().strip("|").split("|")]
    i += 2
    rows = [header]
    while i < len(lines) and lines[i].strip().startswith("|"):
        rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
        i += 1
    return rows, i


def render_table(rows, ctx):
    thead = "".join(f"<th>{inline(c, ctx)}</th>" for c in rows[0])
    body = "".join("<tr>" + "".join(f"<td>{inline(c, ctx)}</td>" for c in r)
                   + "</tr>" for r in rows[1:])
    return ('<div class="table-wrap"><table><thead><tr>' + thead
            + "</tr></thead><tbody>" + body + "</tbody></table></div>")


def collect_list(lines, start, ctx):
    """Sammelt flache Liste (indent, is_ordered, text) und rendert verschachtelt."""
    n = len(lines)
    i = start
    entries = []
    while i < n:
        line = lines[i]
        m = LIST_ITEM_RE.match(line)
        if m:
            entries.append((len(m.group(1)), m.group(2)[0].isdigit(),
                            m.group(3)))
            i += 1
        elif not line.strip():
            j = i
            while j < n and not lines[j].strip():
                j += 1
            if j < n and LIST_ITEM_RE.match(lines[j]):
                i = j
                continue
            break
        elif (line.startswith("    ") or line.startswith("\t")) and entries:
            entries[-1] = (entries[-1][0], entries[-1][1],
                           entries[-1][2] + " " + line.strip())
            i += 1
        else:
            break

    html_str, _ = render_list(entries, ctx, entries[0][0] if entries else 0)
    return html_str, i


def render_list(entries, ctx, indent):
    if not entries:
        return "", 0
    tag = "ol" if entries[0][1] else "ul"
    parts = []
    pos = 0
    while pos < len(entries):
        e_indent, _is_ord, text = entries[pos]
        if e_indent < indent:
            break
        pos += 1
        child_start = pos
        child_end = pos
        while child_end < len(entries) and entries[child_end][0] > indent:
            child_end += 1
        child_html = ""
        if child_end > child_start:
            child_html = render_list(entries[child_start:child_end], ctx,
                                     entries[child_start][0])
        parts.append(f"<li>{inline(text, ctx)}{child_html}</li>")
    return f"<{tag}>{''.join(parts)}</{tag}>", pos


# --------------------------------------------------------------------------
# Komponenten
# --------------------------------------------------------------------------

def render_component(name, attrs, body_lines, ctx):
    if name in ("info", "try"):
        default = "Hinweis" if name == "info" else "Selbst ausprobieren"
        cls = "box-info" if name == "info" else "box-try"
        inner = render_blocks(body_lines, ctx)
        return (f'<aside class="box {cls}"><h3 class="box-title">'
                f'{esc(attrs.get("title", default))}</h3>{inner}</aside>')
    if name == "image":
        return render_image(attrs, ctx)
    if name in ("video", "audio"):
        return render_media_player(name, attrs, ctx)
    if name == "quiz":
        src = attrs.get("src", "")
        ctx["quiz_refs"].append(src)
        return (f'<div class="quiz-slot" data-quiz-src="{esc(src)}"></div>')
    inner = render_blocks(body_lines, ctx)
    return (f'<aside class="box box-info"><h3 class="box-title">'
            f"{esc(name)}</h3>{inner}</aside>")


def resolve_media(src, ctx):
    """Medienpfad aufloesen: erst relativ zur Lesson-Datei, dann per Basename
    in materials/ suchen. Kopiert nach site/assets/media/."""
    lesson_dir = ctx["lesson_dir"]
    direct = os.path.normpath(os.path.join(lesson_dir, src))
    found = direct if os.path.isfile(direct) else None
    if found is None:
        basename = os.path.basename(src)
        for root, _dirs, names in os.walk(MATERIALS):
            if basename in names:
                found = os.path.join(root, basename)
                break
    if found is None:
        return None
    dest = os.path.join(SITE, "assets", "media", os.path.basename(found))
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(found, "rb") as fa:
        data = fa.read()
    old = None
    if os.path.isfile(dest):
        with open(dest, "rb") as fb:
            old = fb.read()
    if data != old:
        with open(dest, "wb") as fb:
            fb.write(data)
    # Herkunft dokumentieren: Materialien-Submodule oder agenten-/dozentengenerierte
    # Datei aus content/ (dann Pfad relativ zum Repo statt zu materials/).
    if os.path.abspath(found).startswith(os.path.abspath(MATERIALS) + os.sep):
        origin = os.path.relpath(found, MATERIALS)
    else:
        origin = "generiert: " + os.path.relpath(found, REPO)
    ctx["media_map"][os.path.basename(found)] = origin
    MEDIA_MAP[os.path.basename(found)] = origin
    return f"assets/media/{os.path.basename(found)}"


def render_image(attrs, ctx):
    src = attrs.get("src", "")
    alt = attrs.get("alt", "")
    caption = attrs.get("caption", "")
    published = resolve_media(src, ctx)
    if published is None:
        return ('<figure class="media-missing"><figcaption>'
                + esc(alt or src)
                + " — Bild nicht verfügbar (Quelldatei fehlt im materials-Submodule)"
                + "</figcaption></figure>")
    cap = f"<figcaption>{esc(caption)}</figcaption>" if caption else ""
    alt_html = f' alt="{esc(alt)}"' if alt else ' alt=""'
    return (f'<figure><img src="{published}" loading="lazy"{alt_html}>'
            f"{cap}</figure>")


def render_media_player(kind, attrs, ctx):
    src = attrs.get("src", "")
    published = resolve_media(src, ctx)
    if published is None:
        return (f'<p class="media-missing">{esc(kind)} {esc(src)} nicht '
                f"verfügbar (Quelldatei fehlt im materials-Submodule).</p>")
    if kind == "audio":
        return f'<audio controls src="{published}"></audio>'
    return (f'<video controls preload="metadata" src="{published}"></video>'
            f'<p><a href="{published}">{esc(kind)} herunterladen</a></p>')


def render_quiz(src, lesson_dir, ctx):
    """Statischer Quiz-Container; JS wird daruebergelegt als Progressive
    Enhancement: ohne JS sind Fragen und Optionen sichtbar, aber nicht
    bewertbar (der Pruef-Button bleibt disabled)."""
    path = os.path.join(lesson_dir, src)
    if not os.path.isfile(path):
        return f'<p class="media-missing">Quiz-Datei {esc(src)} fehlt.</p>'
    data = json.loads(read(path))
    items = data.get("items", [])
    if not items:
        return ""
    quiz_json = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    parts = [f'<section class="quiz" data-quiz="{esc(src)}">']
    parts.append(f'<script type="application/json">{quiz_json}</script>')
    parts.append("<h2>Quiz</h2>")
    for idx, item in enumerate(items):
        parts.append(render_quiz_item(idx, item))
    parts.append("</section>")
    return "\n".join(parts)


def render_quiz_item(idx, item):
    typ = item.get("type", "single-choice")
    q = esc(item.get("question", ""))
    out = [f'<fieldset class="quiz-item" data-item="{idx}" '
           f'data-type="{esc(typ)}">',
           f"<legend>Frage {idx + 1}: {q}</legend>"]
    if typ in ("single-choice", "multiple-choice"):
        input_type = "radio" if typ == "single-choice" else "checkbox"
        for oi, opt in enumerate(item.get("options", [])):
            out.append(f'<label class="quiz-option"><input type="{input_type}" '
                       f'name="q{idx}" value="{oi}"> '
                       f"<span>{esc(opt)}</span></label>")
    else:
        out.append(f'<input type="text" class="quiz-text" name="q{idx}" '
                   f'autocomplete="off">')
    out.append('<button type="button" class="quiz-check" disabled>Prüfen</button>')
    out.append('<p class="quiz-feedback" role="status"></p>')
    explanation = item.get("explanation", "")
    if explanation:
        out.append(f'<div class="quiz-explanation" hidden>'
                   f"{esc(explanation)}</div>")
    out.append("</fieldset>")
    return "\n".join(out)


# --------------------------------------------------------------------------
# Frontmatter + Laden
# --------------------------------------------------------------------------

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


def load_chapter(lang, chapter_id):
    chap_dir = os.path.join(CONTENT, lang, chapter_id)
    meta_path = os.path.join(chap_dir, "chapter.json")
    if not os.path.isfile(meta_path):
        return None
    meta = json.loads(read(meta_path))
    lessons = []
    lessons_dir = os.path.join(chap_dir, "lessons")
    if os.path.isdir(lessons_dir):
        for fname in sorted(os.listdir(lessons_dir)):
            if not fname.endswith(".md"):
                continue
            path = os.path.join(lessons_dir, fname)
            fm, body = parse_frontmatter(read(path))
            if fm is None:
                print(f"WARNUNG: {path} ohne Frontmatter — übersprungen",
                      file=sys.stderr)
                continue
            lessons.append({
                "id": fm.get("lesson", os.path.splitext(fname)[0]),
                "title": fm.get("title", ""),
                "order": int(fm.get("order", 0)),
                "chapter": chapter_id,
                "body_md": body,
                "dir": lessons_dir,
                "path": path,
            })
    lessons.sort(key=lambda l: (l["order"], l["id"]))
    return {"id": chapter_id, "meta": meta, "lessons": lessons}


def load_lang(lang):
    chapters = []
    cfg = json.loads(read(os.path.join(REPO, "site-config.json")))
    for chapter_id in cfg["chapter_order"]:
        chap = load_chapter(lang, chapter_id)
        if chap is not None:
            chapters.append(chap)
        else:
            print(f"WARNUNG: Kapitel {chapter_id} fehlt in content/{lang}/",
                  file=sys.stderr)
    return chapters


# --------------------------------------------------------------------------
# Seiten-Templates
# --------------------------------------------------------------------------

PAGE_TEMPLATE = """<!DOCTYPE html>
<html lang="@@LANG@@">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
@@THEME_SNIPPET@@
<title>@@TITLE@@ – @@MODULE_TITLE@@</title>
<link rel="stylesheet" href="@@PREFIX@@assets/css/site.css">
</head>
<body data-module="@@MODULE_ID@@" data-lesson="@@LESSON_ID@@">
<header class="site-header">
<p class="module-line"><a href="@@PREFIX@@index.html" class="module-title">@@MODULE_TITLE@@</a>
<span class="semester">@@SEMESTER@@</span>
<span class="progress-label" data-progress hidden></span>
@@THEME_SWITCH@@</p>
@@BREADCRUMB@@
</header>
<div class="layout">
@@NAV@@
<main class="content">
<article>
<h1>@@TITLE@@</h1>
@@BODY@@
</article>
@@DONETOGGLE@@
@@PREVNEXT@@
<p class="source-note">Quelle: @@SOURCE@@</p>
</main>
</div>
<footer class="site-footer">
<p>@@MODULE_TITLE@@ · @@SEMESTER@@ · @@AUTHOR@@</p>
</footer>
<script src="@@PREFIX@@assets/js/app.js"></script>
</body>
</html>
"""

INDEX_TEMPLATE = """<!DOCTYPE html>
<html lang="@@LANG@@">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
@@THEME_SNIPPET@@
<title>@@MODULE_TITLE@@</title>
<link rel="stylesheet" href="assets/css/site.css">
</head>
<body data-module="@@MODULE_ID@@" data-lesson="">
<header class="site-header">
<p class="module-line"><span class="module-title">@@MODULE_TITLE@@</span>
<span class="semester">@@SEMESTER@@</span>
<span class="progress-label" data-progress hidden></span>
@@THEME_SWITCH@@</p>
</header>
<div class="layout">
@@NAV@@
<main class="content">
<article>
<h1>@@MODULE_TITLE@@</h1>
<p class="subtitle">@@SEMESTER@@ · @@AUTHOR@@</p>
@@INTRO@@
<section class="chapter-overview" aria-label="Kapitel">
<h2>Kapitel</h2>
@@CHAPTERS@@
</section>
@@LITERATURE@@
</article>
</main>
</div>
<footer class="site-footer">
<p>@@MODULE_TITLE@@ · @@SEMESTER@@ · @@AUTHOR@@</p>
</footer>
<script src="assets/js/app.js"></script>
</body>
</html>
"""

# Farbschema-Umschalter (Auto/Dunkel/Hell). Ohne JS bleibt der Schalter
# verborgen (CSS) und allein die System-Präferenz (prefers-color-scheme)
# wirkt. Das Head-Snippet setzt die gespeicherte Wahl frueh, damit nicht
# kurz hell gerendert wird (kein FOUC).
THEME_SNIPPET = (
    '<script>(function(){var d=document.documentElement;d.className+=" js";'
    'try{var t=localStorage.getItem("@@MODULE_ID@@.theme.v1");'
    'if(t==="light"||t==="dark")d.setAttribute("data-theme",t);}'
    'catch(e){}})();</script>')

THEME_SWITCH = (
    '<span class="theme-switch" data-theme-switch role="group" '
    'aria-label="Erscheinungsbild">'
    '<button type="button" data-theme-set="auto" aria-pressed="true">Auto</button>'
    '<button type="button" data-theme-set="dark" aria-pressed="false">Dunkel</button>'
    '<button type="button" data-theme-set="light" aria-pressed="false">Hell</button>'
    '</span>')

# Explizite Erledigt-Markierung pro Seite (Dozenten-Auftrag 2026-12-15):
# kein automatisches Abhaken beim Besuchen. Ohne JS ausgeblendet, da die
# Markierung sonst nicht gespeichert werden koennte.
DONE_BOX = (
    '<div class="done-box" data-done-toggle hidden>'
    '<button type="button" class="done-toggle" data-done aria-pressed="false">'
    '<span class="done-check" aria-hidden="true">✓</span>'
    '<span data-done-label>Als erledigt markieren</span>'
    '</button></div>')


def render_nav(chapters, current_lesson_id, current_chapter_id, base):
    """Statisches Navigations-HTML. `base` ist der relative Pfad-Prefix von
    der aktuellen Seite aus ("../../" auf Lektionsseiten, "" auf der Startseite)."""
    parts = ['<nav class="sidebar-nav" aria-label="Modul-Navigation">']
    parts.append(f'<p class="sidebar-home"><a href="{base}index.html">'
                 "Startseite</a></p>")
    for chap in chapters:
        title = chap["meta"].get("title", chap["id"])
        number = chap["meta"].get("number", "")
        label = f"{number}. {esc(title)}" if number else esc(title)
        open_attr = " open" if chap["id"] == current_chapter_id else ""
        parts.append(f"<details class=\"nav-chapter\"{open_attr}>")
        parts.append(f"<summary>{label}</summary><ul>")
        for idx, les in enumerate(chap["lessons"], start=1):
            current = les["id"] == current_lesson_id
            attrs = ' class="current" aria-current="page"' if current else ""
            # Lektionsnummerierung X.Y gemäss AGENTS.md §6
            lesson_num = f"{number}.{idx}" if number else str(idx)
            parts.append(
                f'<li data-lesson="{esc(les["id"])}">'
                f'<a href="{base}pages/{esc(chap["id"])}/{esc(les["id"])}.html"'
                f"{attrs}><span class=\"lesson-num\">{lesson_num}</span> "
                f"{esc(les['title'] or les['id'])}</a></li>")
        parts.append("</ul></details>")
    parts.append("</nav>")
    return "\n".join(parts)


def lesson_label(chap, les):
    """Anzeigelabel 'X.Y Titel' fuer Breadcrumb und Uebersicht."""
    number = chap["meta"].get("number", "")
    try:
        idx = chap["lessons"].index(les) + 1
    except ValueError:
        idx = None
    if number and idx:
        return f"{number}.{idx} {les['title']}"
    return les["title"]


def render_page(cfg, chap, les, chapters, prev_les, next_les):
    ctx = {"footnotes": {}, "footnote_defs": {}, "media_map": {},
           "quiz_refs": [], "lesson_dir": les["dir"]}
    body = render_blocks(les["body_md"].splitlines(), ctx)

    for src in ctx["quiz_refs"]:
        body = body.replace(
            f'<div class="quiz-slot" data-quiz-src="{esc(src)}"></div>',
            render_quiz(src, les["dir"], ctx))

    if ctx["footnote_defs"]:
        items = []
        for key in sorted(ctx["footnotes"], key=lambda k: ctx["footnotes"][k]):
            text = ctx["footnote_defs"].get(key, "")
            items.append(f'<li id="fn-{esc(key)}">{inline(text, ctx)} '
                         f'<a href="#fnref-{esc(key)}" class="fn-back">↩</a></li>')
        body += ('<section class="footnotes"><h2>Anmerkungen</h2><ol>'
                 + "".join(items) + "</ol></section>")

    module_title = cfg["module"]["title"][cfg["default_language"]]
    base = "../../"  # Lektionsseiten liegen zwei Ebenen unterhalb der Wurzel
    breadcrumb = (
        '<nav class="breadcrumb" aria-label="Brotkrumen">'
        f'<a href="{base}index.html">{esc(module_title)}</a> / '
        f'<a href="{base}index.html#{esc(chap["id"])}">'
        f'{esc(chap["meta"].get("title", chap["id"]))}</a> / '
        f'<span aria-current="page">{esc(lesson_label(chap, les))}</span></nav>')

    prev_next = ['<nav class="prev-next" aria-label="Weiter und zurück">']
    if prev_les:
        prev_next.append(
            f'<a class="prev" rel="prev" '
            f'href="{base}pages/{esc(prev_les["chapter"])}/{esc(prev_les["id"])}.html">'
            f"&larr; {esc(prev_les['title'])}</a>")
    else:
        prev_next.append("<span></span>")
    if next_les:
        prev_next.append(
            f'<a class="next" rel="next" '
            f'href="{base}pages/{esc(next_les["chapter"])}/{esc(next_les["id"])}.html">'
            f'{esc(next_les["title"])} &rarr;</a>')
    prev_next.append("</nav>")
    prev_next = "\n".join(prev_next)

    source = chap["meta"].get("source", "")
    return (PAGE_TEMPLATE
            .replace("@@TITLE@@", esc(les["title"]))
            .replace("@@MODULE_TITLE@@", esc(module_title))
            .replace("@@SEMESTER@@", esc(cfg["module"].get("semester", "")))
            .replace("@@AUTHOR@@", esc(cfg.get("author", "")))
            .replace("@@BREADCRUMB@@", breadcrumb)
            .replace("@@DONETOGGLE@@", DONE_BOX)
            .replace("@@NAV@@", render_nav(chapters, les["id"], chap["id"], base))
            .replace("@@BODY@@", body)
            .replace("@@PREVNEXT@@", prev_next)
            .replace("@@SOURCE@@", esc(source))
            .replace("@@LANG@@", cfg["default_language"])
            .replace("@@THEME_SNIPPET@@", THEME_SNIPPET)
            .replace("@@THEME_SWITCH@@", THEME_SWITCH)
            .replace("@@MODULE_ID@@", esc(cfg["module"]["id"]))
            .replace("@@LESSON_ID@@", esc(les["id"]))
            .replace("@@PREFIX@@", base))


def render_index(cfg, chapters, lang):
    intro = ""
    vorwort_path = os.path.join(CONTENT, lang, "vorwort.md")
    if os.path.isfile(vorwort_path):
        _fm, vorwort_md = parse_frontmatter(read(vorwort_path))
        ctx = {"footnotes": {}, "footnote_defs": {}, "media_map": {},
               "quiz_refs": [], "lesson_dir": os.path.dirname(vorwort_path)}
        intro = render_blocks(vorwort_md.splitlines(), ctx)
        if ctx["footnote_defs"]:
            items = []
            for key in sorted(ctx["footnotes"], key=lambda k: ctx["footnotes"][k]):
                text = ctx["footnote_defs"].get(key, "")
                items.append(f'<li id="fn-{esc(key)}">{inline(text, ctx)} '
                             f'<a href="#fnref-{esc(key)}" class="fn-back">↩</a></li>')
            intro += ('<section class="footnotes"><h2>Anmerkungen</h2><ol>'
                      + "".join(items) + "</ol></section>")

    chap_parts = []
    for chap in chapters:
        title = chap["meta"].get("title", chap["id"])
        number = chap["meta"].get("number", "")
        heading = f"{number}. {esc(title)}" if number else esc(title)
        chap_parts.append(f'<section class="chapter-entry" id="{esc(chap["id"])}">')
        chap_parts.append(f"<h3>{heading}</h3>")
        if chap["meta"].get("description"):
            chap_parts.append(f"<p>{esc(chap['meta']['description'])}</p>")
        chap_parts.append("<ul>")
        for les in chap["lessons"]:
            chap_parts.append(
                f'<li data-lesson="{esc(les["id"])}">'
                f'<a href="pages/{esc(chap["id"])}/{esc(les["id"])}.html">'
                f'{esc(lesson_label(chap, les))}</a></li>')
        chap_parts.append("</ul></section>")
    chapters_html = "\n".join(chap_parts)

    literature = render_literature(cfg)
    module_title = cfg["module"]["title"][cfg["default_language"]]
    return (INDEX_TEMPLATE
            .replace("@@MODULE_TITLE@@", esc(module_title))
            .replace("@@SEMESTER@@", esc(cfg["module"].get("semester", "")))
            .replace("@@AUTHOR@@", esc(cfg.get("author", "")))
            .replace("@@NAV@@", render_nav(chapters, "", "", ""))
            .replace("@@INTRO@@", intro)
            .replace("@@CHAPTERS@@", chapters_html)
            .replace("@@LITERATURE@@", literature)
            .replace("@@LANG@@", cfg["default_language"])
            .replace("@@THEME_SNIPPET@@", THEME_SNIPPET)
            .replace("@@THEME_SWITCH@@", THEME_SWITCH)
            .replace("@@MODULE_ID@@", esc(cfg["module"]["id"])))


BIB_FIELDS = ["author", "title", "year", "publisher", "edition", "journal",
              "doi", "url"]


def strip_braces(value):
    value = value.strip().rstrip(",").strip()
    while len(value) >= 2 and value[0] == "{" and value[-1] == "}":
        value = value[1:-1].strip()
    return value


def parse_bib(text):
    """Minimales BibTeX-Parsing (genug fuer quellen.bib): Ein Eintrag pro
    @typ{key, ... }; der Eintragskoerper wird per geschweifte-Klammern-Matching
    abgegrenzt (Einträge können mit }} auf einer Zeile enden). Felder werden
    zeilenweise gelesen, aeussere geschweifte Klammern (auch doppelt) entfernt."""
    entries = []
    pos = 0
    head_re = re.compile(r"@\w+\{")
    key_re = re.compile(r"([^,]+),")
    while True:
        m = head_re.search(text, pos)
        if not m:
            break
        km = key_re.match(text, m.end())
        if not km:
            pos = m.end()
            continue
        key = km.group(1).strip()
        depth = 0
        i = m.end() - 1  # Position der oeffnenden {
        while i < len(text):
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
                if depth == 0:
                    break
            i += 1
        body = text[km.end():i]
        entry = {"key": key}
        for line in body.splitlines():
            fm = re.match(r"\s*(\w+)\s*=\s*(.+?),?\s*$", line)
            if fm and fm.group(1) in BIB_FIELDS:
                entry[fm.group(1)] = strip_braces(fm.group(2))
        entries.append(entry)
        pos = i + 1
    return entries


def render_literature(cfg):
    bib_path = os.path.join(MATERIALS, "Skript", "Betriebssysteme", "quellen.bib")
    if not os.path.isfile(bib_path):
        return ""
    entries = parse_bib(read(bib_path))
    if not entries:
        return ""
    parts = ['<section class="literature" id="literatur"><h2>Literatur</h2><ul>']
    for e in sorted(entries, key=lambda e: e.get("key", "")):
        bits = []
        if e.get("author"):
            bits.append(e["author"])
        if e.get("year"):
            bits.append(f"({e['year']})")
        title = e.get("title", e.get("key", ""))
        bits.append(f"<em>{esc(title)}</em>")
        detail = []
        if e.get("publisher"):
            detail.append(e["publisher"])
        if e.get("edition"):
            detail.append(f"{e['edition']} Auflage")
        if e.get("journal"):
            detail.append(e["journal"])
        if detail:
            bits.append(", ".join(detail))
        doi = e.get("doi") or e.get("url")
        if doi:
            if not doi.startswith("http"):
                doi = "https://doi.org/" + doi
            bits.append(f'<a href="{esc(doi)}">DOI/Link</a>')
        parts.append("<li>" + " ".join(esc(b) if not b.startswith("<") else b
                                      for b in bits) + "</li>")
    parts.append("</ul><p>Alle im Skript verwendeten Literaturquellen "
                 "(aus <code>quellen.bib</code>).</p></section>")
    return "\n".join(parts)


# --------------------------------------------------------------------------
# Manifest + Main
# --------------------------------------------------------------------------

def write_manifest(cfg, chapters):
    data = {
        "module": cfg["module"],
        "default_language": cfg["default_language"],
        "chapters": [],
    }
    for chap in chapters:
        data["chapters"].append({
            "id": chap["id"],
            "title": chap["meta"].get("title", chap["id"]),
            "number": chap["meta"].get("number"),
            "source": chap["meta"].get("source", ""),
            "lessons": [{
                "id": les["id"],
                "title": les["title"],
                "order": les["order"],
                "has_quiz": os.path.isfile(
                    os.path.join(les["dir"], les["id"] + ".quiz.json")),
            } for les in chap["lessons"]],
        })
    write(os.path.join(SITE, "data", "manifest.json"),
          json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def git_guard():
    """Bricht ab, wenn generierte Dateien unter site/ manuell geaendert wurden
    (AGENTS.md §9.2). Assets unter site/assets/css|js sind handgeschriebene,
    committete Quellen und werden vom Build nicht beruehrt; sie werden durch
    Git selbst abgesichert."""
    res = subprocess.run(
        ["git", "-C", REPO, "status", "--porcelain", "--",
         "site/index.html", "site/pages", "site/data"],
        capture_output=True, text=True)
    if res.returncode != 0:
        return True  # kein git -> keine Pruefung moeglich
    # Untracked (??) sind Dateien aus dem eigenen letzten Build, die noch
    # nicht committet sind — keine manuellen Edits. Abbrechen nur bei
    # echten Aenderungen (M, D, R, …) an getrackten Dateien.
    modified = [line for line in res.stdout.splitlines()
                if line.strip() and not line.startswith("??")]
    if modified:
        print("ABBRUCH: generierte Dateien unter site/ haben uncommierte "
              "Aenderungen (manuelle Dozenten-Edits?). Erst committen oder "
              "mit --force ignorieren.\n" + "\n".join(modified),
              file=sys.stderr)
        return False
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true",
                    help="Build trotz uncommierter site/-Aenderungen ausfuehren")
    args = ap.parse_args()

    if not args.force and not git_guard():
        return 1

    cfg = json.loads(read(os.path.join(REPO, "site-config.json")))
    lang = cfg["default_language"]
    chapters = load_lang(lang)
    if not chapters:
        print("Keine Kapitel in content/ gefunden.", file=sys.stderr)
        return 1

    flat = [les for chap in chapters for les in chap["lessons"]]
    write(os.path.join(SITE, "index.html"), render_index(cfg, chapters, lang))
    expected = {}
    for fi, les in enumerate(flat):
        prev_les = flat[fi - 1] if fi > 0 else None
        next_les = flat[fi + 1] if fi + 1 < len(flat) else None
        chap = next(c for c in chapters if c["id"] == les["chapter"])
        page = render_page(cfg, chap, les, chapters, prev_les, next_les)
        write(os.path.join(SITE, "pages", chap["id"], les["id"] + ".html"),
              page)
        expected.setdefault(chap["id"], set()).add(les["id"] + ".html")

    # Stale-Cleanup: Seiten unter site/pages/, die im aktuellen content/-Stand
    # nicht mehr existieren (umbenannte/verschobene Lektionen), werden entfernt.
    # Gelöschte Dateien werden geloggt; git zeigt die Loeschungen im Diff.
    pages_root = os.path.join(SITE, "pages")
    removed = []
    if os.path.isdir(pages_root):
        for chap_dir in sorted(os.listdir(pages_root)):
            cdir = os.path.join(pages_root, chap_dir)
            if not os.path.isdir(cdir):
                continue
            keep = expected.get(chap_dir, set())
            for name in sorted(os.listdir(cdir)):
                if name.endswith(".html") and name not in keep:
                    os.remove(os.path.join(cdir, name))
                    removed.append(f"{chap_dir}/{name}")
            if not os.listdir(cdir):
                os.rmdir(cdir)
    if removed:
        print("Stale-Cleanup, entfernt:")
        for rel in removed:
            print("  - site/pages/" + rel)

    write_manifest(cfg, chapters)

    # Media-Zuordnungen aus diesem Build-Lauf mergen (resolve_media hat sie in
    # MEDIA_MAP gesammelt) und dauerhaft unter site/data/media-map.json fuehren.
    media_map_path = os.path.join(SITE, "data", "media-map.json")
    existing = {}
    if os.path.isfile(media_map_path):
        existing = json.loads(read(media_map_path))
    existing.update(MEDIA_MAP)
    write(media_map_path, json.dumps(existing, ensure_ascii=False, indent=2)
          + "\n")

    print(f"Build fertig: {len(chapters)} Kapitel, {len(flat)} Lektionen "
          f"-> {os.path.relpath(SITE, REPO)}/")
    return 0


# Sammel-Registry fuer Media-Zuordnungen (ueberschreibt pro Build-Lauf)
MEDIA_MAP = {}


if __name__ == "__main__":
    MEDIA_MAP = {}
    sys.exit(main())