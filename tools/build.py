#!/usr/bin/env python3
"""Statischer Build: content/ -> site/.

Lauf:  python3 tools/build.py [--force]

Regeln (siehe AGENTS.md):
- Mehrsprachig (AGENTS.md §5): pro Sprache in content/<lang>/ wird
  site/<lang>/ erzeugt; site/index.html ist die Sprach-Landing-Seite.
  Gebaut werden nur Sprachen mit eigenem content/-Verzeichnis.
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
HANDWRITTEN = os.path.join(REPO, "tools", "site")  # css/js-Quellen des Builds

# --------------------------------------------------------------------------
# Mehrsprachigkeit (AGENTS.md §5): UI-Texte pro Sprache.
# STRINGS wird pro Sprache via set_strings() gesetzt; t() faellt auf
# Deutsch zurueck. Ein Teil davon wird zusaetzlich als JSON in die Seiten
# eingebettet, damit app.js (Fortschritt, Quiz) die Sprache kennt.
# --------------------------------------------------------------------------

UI_STRINGS = {
    "de": {
        "note_default_title": "Hinweis",
        "try_default_title": "Selbst ausprobieren",
        "quiz_heading": "Quiz",
        "question_n": "Frage {n}:",
        "quiz_check": "Prüfen",
        "footnotes_heading": "Anmerkungen",
        "source_label": "Quelle:",
        "chapters_heading": "Kapitel",
        "literature_heading": "Literatur",
        "literature_note": "Alle im Skript verwendeten Literaturquellen "
                           "(aus <code>quellen.bib</code>).",
        "edition_suffix": " Auflage",
        "doi_link": "DOI/Link",
        "home": "Startseite",
        "nav_aria": "Modul-Navigation",
        "breadcrumb_aria": "Brotkrumen",
        "prevnext_aria": "Weiter und zurück",
        "theme_label": "Erscheinungsbild",
        "theme_auto": "Auto",
        "theme_dark": "Dunkel",
        "theme_light": "Hell",
        "media_img_missing": "— Bild nicht verfügbar (Quelldatei fehlt im "
                             "materials-Submodule)",
        "media_missing": "{kind} {src} nicht verfügbar (Quelldatei fehlt im "
                         "materials-Submodule).",
        "quiz_missing": "Quiz-Datei {src} fehlt.",
        "media_download": "{kind} herunterladen",
        "lang_label": "Sprache",
        "lang_all": "Alle Sprachen",
        "original_badge": "Originalfassung",
        "mt_badge": "maschinell übersetzt",
        "creation_notice_title": "Hinweis zur Erstellung",
        "creation_notice_body": "Diese Lernplattform wurde mit Hilfe eines "
                                "Sprachmodells erstellt und kann Fehler "
                                "enthalten. Bitte Informationen kritisch "
                                "hinterfragen und Verbesserungshinweise an "
                                "den Dozenten senden.",
        "landing_lead": "Willkommen zur Lernplattform. Wählen Sie eine "
                        "Sprache — alle Sprachversionen sind jederzeit "
                        "wechselseitig verfügbar; Lernfortschritt und "
                        "Quizstände gelten geräte- und "
                        "sprachenübergreifend.",
        # Laufzeit-Texte (app.js)
        "progress_done": "{done} von {total} Lektionen erledigt",
        "done_mark": "Als erledigt markieren",
        "done_unmark": "Erledigt — anklicken zum Zurücksetzen",
        "quiz_solved": "Bereits gelöst.",
        "quiz_noanswer": "Bitte eine Antwort wählen.",
        "quiz_correct": "Richtig!",
        "quiz_wrong1": "Leider falsch. Nochmal versuchen.",
        "quiz_wrong2": "Leider falsch — die Erklärung steht unten.",
    },
    "en": {
        "note_default_title": "Note",
        "try_default_title": "Try it yourself",
        "quiz_heading": "Quiz",
        "question_n": "Question {n}:",
        "quiz_check": "Check",
        "footnotes_heading": "Notes",
        "source_label": "Source:",
        "chapters_heading": "Chapters",
        "literature_heading": "Literature",
        "literature_note": "All literature sources used in the script "
                           "(from <code>quellen.bib</code>).",
        "edition_suffix": " edition",
        "doi_link": "DOI/link",
        "home": "Home",
        "nav_aria": "Module navigation",
        "breadcrumb_aria": "Breadcrumb",
        "prevnext_aria": "Previous and next",
        "theme_label": "Appearance",
        "theme_auto": "Auto",
        "theme_dark": "Dark",
        "theme_light": "Light",
        "media_img_missing": "— image not available (source file missing in "
                             "the materials submodule)",
        "media_missing": "{kind} {src} is not available (source file missing "
                         "in the materials submodule).",
        "quiz_missing": "Quiz file {src} is missing.",
        "media_download": "Download {kind}",
        "lang_label": "Language",
        "lang_all": "All languages",
        "original_badge": "Original version",
        "mt_badge": "machine-translated",
        "creation_notice_title": "Note on creation",
        "creation_notice_body": "This learning platform was created with the "
                                "help of a language model and may contain "
                                "errors. Please evaluate the information "
                                "critically and send suggestions for "
                                "improvement to the instructor.",
        "landing_lead": "Welcome to the learning platform. Choose a language "
                        "— all language versions are mutually available at "
                        "any time; progress and quiz states are shared "
                        "across devices and languages.",
        "progress_done": "{done} of {total} lessons completed",
        "done_mark": "Mark as completed",
        "done_unmark": "Completed — click to reset",
        "quiz_solved": "Already solved.",
        "quiz_noanswer": "Please choose an answer.",
        "quiz_correct": "Correct!",
        "quiz_wrong1": "Wrong. Try again.",
        "quiz_wrong2": "Wrong — the explanation is shown below.",
    },
    "fr": {
        "note_default_title": "Note",
        "try_default_title": "À vous d'essayer",
        "quiz_heading": "Quiz",
        "question_n": "Question {n} :",
        "quiz_check": "Vérifier",
        "footnotes_heading": "Notes",
        "source_label": "Source :",
        "chapters_heading": "Chapitres",
        "literature_heading": "Bibliographie",
        "literature_note": "Toutes les sources bibliographiques utilisées "
                           "dans le cours (de <code>quellen.bib</code>).",
        "edition_suffix": " édition",
        "doi_link": "DOI/lien",
        "home": "Accueil",
        "nav_aria": "Navigation du module",
        "breadcrumb_aria": "Fil d'Ariane",
        "prevnext_aria": "Précédent et suivant",
        "theme_label": "Apparence",
        "theme_auto": "Auto",
        "theme_dark": "Sombre",
        "theme_light": "Clair",
        "media_img_missing": "— image non disponible (fichier source manquant "
                             "dans le sous-module materials)",
        "media_missing": "{kind} {src} n'est pas disponible (fichier source "
                         "manquant dans le sous-module materials).",
        "quiz_missing": "Le fichier quiz {src} est manquant.",
        "media_download": "Télécharger {kind}",
        "lang_label": "Langue",
        "lang_all": "Toutes les langues",
        "original_badge": "Version originale",
        "mt_badge": "traduit automatiquement",
        "creation_notice_title": "Note sur la création",
        "creation_notice_body": "Cette plateforme d'apprentissage a été créée "
                                "avec l'aide d'un modèle de langage et peut "
                                "contenir des erreurs. Veuillez évaluer les "
                                "informations de manière critique et envoyer "
                                "vos suggestions d'amélioration à "
                                "l'enseignant.",
        "landing_lead": "Bienvenue sur la plateforme d'apprentissage. "
                        "Choisissez une langue — toutes les versions "
                        "linguistiques sont disponibles à tout moment ; la "
                        "progression et les états des quiz sont partagés "
                        "entre les appareils et les langues.",
        "progress_done": "{done} leçons sur {total} terminées",
        "done_mark": "Marquer comme terminée",
        "done_unmark": "Terminée — cliquer pour réinitialiser",
        "quiz_solved": "Déjà résolu.",
        "quiz_noanswer": "Veuillez choisir une réponse.",
        "quiz_correct": "Correct !",
        "quiz_wrong1": "Incorrect. Réessayez.",
        "quiz_wrong2": "Incorrect — l'explication est affichée ci-dessous.",
    },
    "es": {
        "note_default_title": "Nota",
        "try_default_title": "Pruébalo tú mismo",
        "quiz_heading": "Cuestionario",
        "question_n": "Pregunta {n}:",
        "quiz_check": "Comprobar",
        "footnotes_heading": "Notas",
        "source_label": "Fuente:",
        "chapters_heading": "Capítulos",
        "literature_heading": "Bibliografía",
        "literature_note": "Todas las fuentes bibliográficas utilizadas en el "
                           "apunte (de <code>quellen.bib</code>).",
        "edition_suffix": " edición",
        "doi_link": "DOI/enlace",
        "home": "Inicio",
        "nav_aria": "Navegación del módulo",
        "breadcrumb_aria": "Ruta de navegación",
        "prevnext_aria": "Anterior y siguiente",
        "theme_label": "Apariencia",
        "theme_auto": "Auto",
        "theme_dark": "Oscuro",
        "theme_light": "Claro",
        "media_img_missing": "— imagen no disponible (archivo de origen "
                             "faltante en el submódulo de materiales)",
        "media_missing": "{kind} {src} no está disponible (archivo de origen "
                         "faltante en el submódulo de materiales).",
        "quiz_missing": "Falta el archivo del cuestionario {src}.",
        "media_download": "Descargar {kind}",
        "lang_label": "Idioma",
        "lang_all": "Todos los idiomas",
        "original_badge": "Versión original",
        "mt_badge": "traducido automáticamente",
        "creation_notice_title": "Nota sobre la creación",
        "creation_notice_body": "Esta plataforma de aprendizaje se creó con "
                                "la ayuda de un modelo de lenguaje y puede "
                                "contener errores. Evalúe la información "
                                "críticamente y envíe sugerencias de mejora "
                                "al profesor.",
        "landing_lead": "Bienvenido a la plataforma de aprendizaje. Elija un "
                        "idioma — todas las versiones lingüísticas están "
                        "disponibles en cualquier momento; el progreso y el "
                        "estado de los cuestionarios se comparten entre "
                        "dispositivos e idiomas.",
        "progress_done": "{done} de {total} lecciones completadas",
        "done_mark": "Marcar como completada",
        "done_unmark": "Completada — clic para restablecer",
        "quiz_solved": "Ya resuelto.",
        "quiz_noanswer": "Por favor, elija una respuesta.",
        "quiz_correct": "¡Correcto!",
        "quiz_wrong1": "Incorrecto. Inténtelo de nuevo.",
        "quiz_wrong2": "Incorrecto — la explicación se muestra debajo.",
    },
    "it": {
        "note_default_title": "Nota",
        "try_default_title": "Prova tu",
        "quiz_heading": "Quiz",
        "question_n": "Domanda {n}:",
        "quiz_check": "Verifica",
        "footnotes_heading": "Note",
        "source_label": "Fonte:",
        "chapters_heading": "Capitoli",
        "literature_heading": "Bibliografia",
        "literature_note": "Tutte le fonti bibliografiche utilizzate nel "
                           "dispense (da <code>quellen.bib</code>).",
        "edition_suffix": " edizione",
        "doi_link": "DOI/collegamento",
        "home": "Home",
        "nav_aria": "Navigazione del modulo",
        "breadcrumb_aria": "Percorso",
        "prevnext_aria": "Precedente e successivo",
        "theme_label": "Aspetto",
        "theme_auto": "Auto",
        "theme_dark": "Scuro",
        "theme_light": "Chiaro",
        "media_img_missing": "— immagine non disponibile (file sorgente "
                             "mancante nel sottomodulo dei materiali)",
        "media_missing": "{kind} {src} non è disponibile (file sorgente "
                         "mancante nel sottomodulo dei materiali).",
        "quiz_missing": "Il file del quiz {src} è mancante.",
        "media_download": "Scarica {kind}",
        "lang_label": "Lingua",
        "lang_all": "Tutte le lingue",
        "original_badge": "Versione originale",
        "mt_badge": "tradotto automaticamente",
        "creation_notice_title": "Nota sulla creazione",
        "creation_notice_body": "Questa piattaforma di apprendimento è stata "
                                "creata con l'aiuto di un modello linguistico "
                                "e può contenere errori. Valuta criticamente "
                                "le informazioni e invia suggerimenti di "
                                "miglioramento al docente.",
        "landing_lead": "Benvenuto nella piattaforma di apprendimento. "
                        "Scegli una lingua — tutte le versioni linguistiche "
                        "sono disponibili in qualsiasi momento; i progressi e "
                        "gli stati dei quiz sono condivisi tra dispositivi e "
                        "lingue.",
        "progress_done": "{done} lezioni completate su {total}",
        "done_mark": "Segna come completata",
        "done_unmark": "Completata — clicca per reimpostare",
        "quiz_solved": "Già risolto.",
        "quiz_noanswer": "Si prega di scegliere una risposta.",
        "quiz_correct": "Corretto!",
        "quiz_wrong1": "Sbagliato. Riprova.",
        "quiz_wrong2": "Sbagliato — la spiegazione è mostrata sotto.",
    },
    "pt": {
        "note_default_title": "Nota",
        "try_default_title": "Experimente você mesmo",
        "quiz_heading": "Questionário",
        "question_n": "Pergunta {n}:",
        "quiz_check": "Verificar",
        "footnotes_heading": "Notas",
        "source_label": "Fonte:",
        "chapters_heading": "Capítulos",
        "literature_heading": "Bibliografia",
        "literature_note": "Todas as fontes bibliográficas utilizadas nas "
                           "notas do curso (de <code>quellen.bib</code>).",
        "edition_suffix": " edição",
        "doi_link": "DOI/link",
        "home": "Página inicial",
        "nav_aria": "Navegação do módulo",
        "breadcrumb_aria": "Trilha de navegação",
        "prevnext_aria": "Anterior e próximo",
        "theme_label": "Aparência",
        "theme_auto": "Auto",
        "theme_dark": "Escuro",
        "theme_light": "Claro",
        "media_img_missing": "— imagem não disponível (arquivo de origem "
                             "ausente no submodule de materiais)",
        "media_missing": "{kind} {src} não está disponível (arquivo de origem "
                         "ausente no submodule de materiais).",
        "quiz_missing": "O arquivo do questionário {src} está ausente.",
        "media_download": "Baixar {kind}",
        "lang_label": "Idioma",
        "lang_all": "Todos os idiomas",
        "original_badge": "Versão original",
        "mt_badge": "traduzido automaticamente",
        "creation_notice_title": "Nota sobre a criação",
        "creation_notice_body": "Esta plataforma de aprendizagem foi criada "
                                "com a ajuda de um modelo de linguagem e pode "
                                "conter erros. Avalie as informações "
                                "criticamente e envie sugestões de melhoria "
                                "ao instrutor.",
        "landing_lead": "Bem-vindo à plataforma de aprendizagem. Escolha um "
                        "idioma — todas as versões linguísticas estão "
                        "disponíveis a qualquer momento; o progresso e os "
                        "estados dos questionários são compartilhados entre "
                        "dispositivos e idiomas.",
        "progress_done": "{done} de {total} lições concluídas",
        "done_mark": "Marcar como concluída",
        "done_unmark": "Concluída — clique para redefinir",
        "quiz_solved": "Já resolvido.",
        "quiz_noanswer": "Por favor, escolha uma resposta.",
        "quiz_correct": "Correto!",
        "quiz_wrong1": "Incorreto. Tente novamente.",
        "quiz_wrong2": "Incorreto — a explicação é mostrada abaixo.",
    },
    "nl": {
        "note_default_title": "Opmerking",
        "try_default_title": "Probeer het zelf",
        "quiz_heading": "Quiz",
        "question_n": "Vraag {n}:",
        "quiz_check": "Controleren",
        "footnotes_heading": "Aantekeningen",
        "source_label": "Bron:",
        "chapters_heading": "Hoofdstukken",
        "literature_heading": "Literatuur",
        "literature_note": "Alle literatuurbronen die in het script zijn "
                           "gebruikt (uit <code>quellen.bib</code>).",
        "edition_suffix": " editie",
        "doi_link": "DOI/link",
        "home": "Startpagina",
        "nav_aria": "Module-navigatie",
        "breadcrumb_aria": "Kruimelpad",
        "prevnext_aria": "Vorige en volgende",
        "theme_label": "Weergave",
        "theme_auto": "Auto",
        "theme_dark": "Donker",
        "theme_light": "Licht",
        "media_img_missing": "— afbeelding niet beschikbaar (bronbestand "
                             "ontbreekt in de materials-submodule)",
        "media_missing": "{kind} {src} is niet beschikbaar (bronbestand "
                         "ontbreekt in de materials-submodule).",
        "quiz_missing": "Quizbestand {src} ontbreekt.",
        "media_download": "{kind} downloaden",
        "lang_label": "Taal",
        "lang_all": "Alle talen",
        "original_badge": "Originele versie",
        "mt_badge": "machinaal vertaald",
        "creation_notice_title": "Opmerking bij de totstandkoming",
        "creation_notice_body": "Dit leerplatform is met behulp van een "
                                "taalmodel gemaakt en kan fouten bevatten. "
                                "Beoordeel de informatie kritisch en stuur "
                                "verbetersuggesties naar de docent.",
        "landing_lead": "Welkom op het leerplatform. Kies een taal — alle "
                        "taalversies zijn op elk moment onderling "
                        "beschikbaar; voortgang en quizstanden gelden "
                        "apparaat- en taaloverkoepelend.",
        "progress_done": "{done} van de {total} lessen voltooid",
        "done_mark": "Markeren als voltooid",
        "done_unmark": "Voltooid — klik om terug te zetten",
        "quiz_solved": "Al opgelost.",
        "quiz_noanswer": "Kies een antwoord.",
        "quiz_correct": "Correct!",
        "quiz_wrong1": "Helaas fout. Probeer het nog eens.",
        "quiz_wrong2": "Helaas fout — de uitleg staat hieronder.",
    },
    "ar": {
        "note_default_title": "تنبيه",
        "try_default_title": "جرّب بنفسك",
        "quiz_heading": "اختبار",
        "question_n": "السؤال {n}:",
        "quiz_check": "تحقّق",
        "footnotes_heading": "الحواشي",
        "source_label": "المصدر:",
        "chapters_heading": "الفصول",
        "literature_heading": "المراجع",
        "literature_note": "جميع المراجع الواردة في المقرر "
                           "(من ملف <code>quellen.bib</code>).",
        "edition_suffix": " الطبعة",
        "doi_link": "معرّف DOI/رابط",
        "home": "الصفحة الرئيسية",
        "nav_aria": "التنقل في الوحدة",
        "breadcrumb_aria": "مسار التنقل",
        "prevnext_aria": "التقدّم والرجوع",
        "theme_label": "المظهر",
        "theme_auto": "تلقائي",
        "theme_dark": "داكن",
        "theme_light": "فاتح",
        "media_img_missing": "— الصورة غير متوفرة (الملف المصدر غير موجود في "
                             "وحدة materials)",
        "media_missing": "{kind} {src} غير متوفر (الملف المصدر غير موجود في "
                         "وحدة materials).",
        "quiz_missing": "ملف الاختبار {src} غير موجود.",
        "media_download": "تنزيل {kind}",
        "lang_label": "اللغة",
        "lang_all": "جميع اللغات",
        "original_badge": "النص الأصلي",
        "mt_badge": "مترجم آليًا",
        "creation_notice_title": "تنبيه بشأن إنشاء المنصة",
        "creation_notice_body": "أُنشئت هذه المنصة التعليمية بمساعدة نموذج "
                                "لغوي، وقد تحتوي على أخطاء. يرجى التحقق "
                                "النقدي من المعلومات وإرسال ملاحظات "
                                "التحسين إلى المدرّس.",
        "landing_lead": "مرحبًا بكم في منصة التعلّم. اختر لغة — جميع نسخ "
                        "اللغات متاحة للتبديل في أي وقت؛ يتقدّم التعلّم ونتائج "
                        "الاختبارات عبر الأجهزة واللغات.",
        "progress_done": "تم إنجاز {done} من {total} الدروس",
        "done_mark": "تعليم كمنجز",
        "done_unmark": "منجز — انقر لإلغاء التعليم",
        "quiz_solved": "تم حله مسبقًا.",
        "quiz_noanswer": "يرجى اختيار إجابة.",
        "quiz_correct": "صحيح!",
        "quiz_wrong1": "للأسف خطأ. حاول مرة أخرى.",
        "quiz_wrong2": "للأسف خطأ — الشرح موجود أدناه.",
    },
    "pl": {
        "note_default_title": "Uwaga",
        "try_default_title": "Wypróbuj samodzielnie",
        "quiz_heading": "Quiz",
        "question_n": "Pytanie {n}:",
        "quiz_check": "Sprawdź",
        "footnotes_heading": "Przypisy",
        "source_label": "Źródło:",
        "chapters_heading": "Rozdziały",
        "literature_heading": "Literatura",
        "literature_note": "Wszystkie źródła literaturowe wykorzystane "
                           "w skrypcie (z pliku <code>quellen.bib</code>).",
        "edition_suffix": " wyd.",
        "doi_link": "DOI/link",
        "home": "Strona główna",
        "nav_aria": "Nawigacja modułu",
        "breadcrumb_aria": "Ścieżka nawigacji",
        "prevnext_aria": "Dalej i wstecz",
        "theme_label": "Wygląd",
        "theme_auto": "Auto",
        "theme_dark": "Ciemny",
        "theme_light": "Jasny",
        "media_img_missing": "— Obraz niedostępny (plik źródłowy brakuje "
                             "w podmodule materials)",
        "media_missing": "{kind} {src} niedostępne (plik źródłowy brakuje "
                         "w podmodule materials).",
        "quiz_missing": "Plik quizu {src} nie istnieje.",
        "media_download": "Pobierz {kind}",
        "lang_label": "Język",
        "lang_all": "Wszystkie języki",
        "original_badge": "Wersja oryginalna",
        "mt_badge": "tłumaczone maszynowo",
        "creation_notice_title": "Uwaga dotycząca tworzenia platformy",
        "creation_notice_body": "Ta platforma edukacyjna została stworzona "
                                "przy pomocy modelu językowego i może "
                                "zawierać błędy. Prosimy o krytyczną "
                                "weryfikację informacji i przesyłanie uwag "
                                "do prowadzącego.",
        "landing_lead": "Witamy na platformie edukacyjnej. Wybierz język — "
                        "wszystkie wersje językowe są w każdej chwili "
                        "dostępne; postęp nauki i wyniki quizów obowiązują "
                        "niezależnie od urządzenia i języka.",
        "progress_done": "Ukończono {done} z {total} lekcji",
        "done_mark": "Oznacz jako ukończone",
        "done_unmark": "Ukończone — kliknij, aby cofnąć",
        "quiz_solved": "Już rozwiązane.",
        "quiz_noanswer": "Proszę wybrać odpowiedź.",
        "quiz_correct": "Poprawnie!",
        "quiz_wrong1": "Niestety błędnie. Spróbuj ponownie.",
        "quiz_wrong2": "Niestety błędnie — wyjaśnienie jest poniżej.",
    },
}

# Laufzeit-Teilmenge fuer app.js (Fortschritt + Quiz-Feedback).
RUNTIME_KEYS = ["progress_done", "done_mark", "done_unmark", "quiz_solved",
                "quiz_noanswer", "quiz_correct", "quiz_wrong1", "quiz_wrong2"]

LANG_NAMES = {
    "de": "Deutsch", "en": "English", "fr": "Français", "es": "Español",
    "it": "Italiano", "pt": "Português", "nl": "Nederlands",
    "ru": "Русский", "uk": "Українська", "zh": "中文", "ja": "日本語",
    "ko": "한국어", "pl": "Polski", "cs": "Čeština", "tr": "Türkçe",
    "ar": "العربية",
}

STRINGS = dict(UI_STRINGS["de"])


def set_strings(lang, default_lang="de"):
    global STRINGS
    STRINGS = dict(UI_STRINGS.get(default_lang, UI_STRINGS["de"]))
    STRINGS.update(UI_STRINGS.get(lang, {}))


def t(key):
    return STRINGS.get(key, UI_STRINGS["de"].get(key, key))


def runtime_strings(lang, default_lang="de"):
    """Teilmenge der UI-Texte fuer app.js; fehlende Sprachen fallen auf DE zurueck."""
    base = dict(UI_STRINGS.get(default_lang, UI_STRINGS["de"]))
    base.update(UI_STRINGS.get(lang, {}))
    return {k: base[k] for k in RUNTIME_KEYS if k in base}


def module_title(cfg, lang):
    titles = cfg["module"].get("title", {})
    default = cfg.get("default_language", "de")
    return titles.get(lang) or titles.get(default) or next(iter(titles.values()), "")


def semester_for(cfg, lang):
    """Semester-Bezeichnung pro Sprache (config kann Objekt oder String enthalten)."""
    sem = cfg["module"].get("semester", "")
    if isinstance(sem, dict):
        default = cfg.get("default_language", "de")
        return sem.get(lang) or sem.get(default) or next(iter(sem.values()), "")
    return sem


def dir_attr_for(lang):
    """RTL-Sprachen bekommen dir=\"rtl\" am <html>-Tag."""
    return ' dir="rtl"' if lang == "ar" else ""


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
        default = t("note_default_title") if name == "info" else t("try_default_title")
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
    """Medienpfad aufloesen: erst relativ zur Lesson-Datei, dann am gleichen
    relativen Pfad unterhalb der Standard-Sprache (Medien sind sprachneutral
    und liegen nur in content/<default>/.../media/), dann per Basename in
    materials/ suchen. Kopiert nach site/<lang>/assets/media/ (ctx['media_dir'])."""
    lesson_dir = ctx["lesson_dir"]
    default_lang = ctx.get("default_lang", "de")
    direct = os.path.normpath(os.path.join(lesson_dir, src))
    found = direct if os.path.isfile(direct) else None
    if found is None and default_lang != "":
        # Gleicher Relativpfad unter der Standard-Sprache (z. B.
        # content/de/06-eingabeausgabe/media/x.svg fuer eine en-Lektion):
        # lesson_dir liegt unter content/<lang>/<chap>/lessons/; das
        # Gegenstueck unter content/<default>/<chap>/lessons/ wird gesucht.
        rel = os.path.relpath(lesson_dir, os.path.join(CONTENT, ctx["lang"]))
        fallback = os.path.normpath(os.path.join(
            CONTENT, default_lang, rel, src))
        if os.path.isfile(fallback):
            found = fallback
    if found is None:
        basename = os.path.basename(src)
        for root, _dirs, names in os.walk(MATERIALS):
            if basename in names:
                found = os.path.join(root, basename)
                break
    if found is None:
        return None
    dest = os.path.join(ctx["media_dir"], os.path.basename(found))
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
    # ctx["media_prefix"] ist der relative Weg von der aktuellen Seite zur
    # Sprach-Wurzel ("../../" auf Lektionsseiten, "" auf Sprach-Übersichten).
    return (ctx.get("media_prefix", "")
            + f"assets/media/{os.path.basename(found)}")


def render_image(attrs, ctx):
    src = attrs.get("src", "")
    alt = attrs.get("alt", "")
    caption = attrs.get("caption", "")
    published = resolve_media(src, ctx)
    if published is None:
        return ('<figure class="media-missing"><figcaption>'
                + esc(alt or src) + " " + esc(t("media_img_missing"))
                + "</figcaption></figure>")
    cap = f"<figcaption>{esc(caption)}</figcaption>" if caption else ""
    alt_html = f' alt="{esc(alt)}"' if alt else ' alt=""'
    return (f'<figure><img src="{published}" loading="lazy"{alt_html}>'
            f"{cap}</figure>")


def render_media_player(kind, attrs, ctx):
    src = attrs.get("src", "")
    published = resolve_media(src, ctx)
    if published is None:
        return ('<p class="media-missing">'
                + esc(t("media_missing").format(kind=kind, src=src))
                + "</p>")
    kind_name = "audio" if kind == "audio" else "video"
    if kind == "audio":
        return f'<audio controls src="{published}"></audio>'
    return (f'<video controls preload="metadata" src="{published}"></video>'
            f'<p><a href="{published}">'
            f'{esc(t("media_download").format(kind=kind_name))}</a></p>')


def render_quiz(src, lesson_dir, ctx):
    """Statischer Quiz-Container; JS wird daruebergelegt als Progressive
    Enhancement: ohne JS sind Fragen und Optionen sichtbar, aber nicht
    bewertbar (der Pruef-Button bleibt disabled)."""
    path = os.path.join(lesson_dir, src)
    if not os.path.isfile(path):
        return ('<p class="media-missing">'
                + esc(t("quiz_missing").format(src=src)) + "</p>")
    data = json.loads(read(path))
    items = data.get("items", [])
    if not items:
        return ""
    quiz_json = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    parts = [f'<section class="quiz" data-quiz="{esc(src)}">']
    parts.append(f'<script type="application/json">{quiz_json}</script>')
    parts.append(f"<h2>{esc(t('quiz_heading'))}</h2>")
    for idx, item in enumerate(items):
        parts.append(render_quiz_item(idx, item))
    parts.append("</section>")
    return "\n".join(parts)


def render_quiz_item(idx, item):
    typ = item.get("type", "single-choice")
    q = esc(item.get("question", ""))
    out = [f'<fieldset class="quiz-item" data-item="{idx}" '
           f'data-type="{esc(typ)}">',
           f"<legend>{esc(t('question_n').format(n=idx + 1))} {q}</legend>"]
    if typ in ("single-choice", "multiple-choice"):
        input_type = "radio" if typ == "single-choice" else "checkbox"
        for oi, opt in enumerate(item.get("options", [])):
            out.append(f'<label class="quiz-option"><input type="{input_type}" '
                       f'name="q{idx}" value="{oi}"> '
                       f"<span>{esc(opt)}</span></label>")
    else:
        out.append(f'<input type="text" class="quiz-text" name="q{idx}" '
                   f'autocomplete="off">')
    out.append(f'<button type="button" class="quiz-check" disabled>'
               f'{esc(t("quiz_check"))}</button>')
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
<html lang="@@LANG@@"@@DIRATTR@@>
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
@@LANGSWITCH@@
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
<p class="source-note">@@SOURCELABEL@@ @@SOURCE@@</p>
</main>
</div>
<footer class="site-footer">
<p>@@MODULE_TITLE@@ · @@SEMESTER@@ · @@AUTHOR@@</p>
</footer>
@@UISTRINGS@@
<script src="@@PREFIX@@assets/js/app.js"></script>
</body>
</html>
"""

INDEX_TEMPLATE = """<!DOCTYPE html>
<html lang="@@LANG@@"@@DIRATTR@@>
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
@@LANGSWITCH@@
</header>
<div class="layout">
@@NAV@@
<main class="content">
<article>
<h1>@@MODULE_TITLE@@</h1>
<p class="subtitle">@@SEMESTER@@ · @@AUTHOR@@</p>
@@INTRO@@
<section class="chapter-overview" aria-label="@@CHAPTERS_HEADING@@">
<h2>@@CHAPTERS_HEADING@@</h2>
@@CHAPTERS@@
</section>
@@LITERATURE@@
</article>
</main>
</div>
<footer class="site-footer">
<p>@@MODULE_TITLE@@ · @@SEMESTER@@ · @@AUTHOR@@</p>
</footer>
@@UISTRINGS@@
<script src="assets/js/app.js"></script>
</body>
</html>
"""

# Sprachauswahl-Landing unter site/index.html (siehe AGENTS.md §5/§6).
LANDING_TEMPLATE = """<!DOCTYPE html>
<html lang="@@LANG@@">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
@@THEME_SNIPPET@@
<title>@@MODULE_TITLE@@</title>
<link rel="stylesheet" href="assets/css/site.css">
</head>
<body data-module="@@MODULE_ID@@" data-lesson="">
<main class="landing">
<p class="landing-kicker">@@SEMESTER@@ · @@AUTHOR@@</p>
<h1>@@MODULE_TITLE@@</h1>
<div class="theme-corner">@@THEME_SWITCH@@</div>
<p class="landing-lead">@@LEAD@@</p>
<section class="lang-grid" aria-label="@@LANG_LABEL@@">
<h2 class="lang-grid-title">@@LANG_LABEL@@</h2>
<ul class="lang-grid-list">
@@LANGCARDS@@
</ul>
</section>
<section class="landing-note">
<h2>@@NOTICE_TITLE@@</h2>
<p>@@NOTICE_BODY@@</p>
</section>
</main>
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

def theme_switch_html():
    """Farbschema-Umschalter (Auto/Dunkel/Hell), lokalisiert. Ohne JS
    bleibt der Schalter verborgen (CSS) und allein die System-Präferenz
    (prefers-color-scheme) wirkt."""
    return (
        '<span class="theme-switch" data-theme-switch role="group" '
        f'aria-label="{esc(t("theme_label"))}">'
        f'<button type="button" data-theme-set="auto" aria-pressed="true">'
        f'{esc(t("theme_auto"))}</button>'
        f'<button type="button" data-theme-set="dark" aria-pressed="false">'
        f'{esc(t("theme_dark"))}</button>'
        f'<button type="button" data-theme-set="light" aria-pressed="false">'
        f'{esc(t("theme_light"))}</button>'
        '</span>')


# Explizite Erledigt-Markierung pro Seite (Dozenten-Auftrag 2026-12-15):
# kein automatisches Abhaken beim Besuchen. Ohne JS ausgeblendet, da die
# Markierung sonst nicht gespeichert werden koennte.
def done_box_html():
    return (
        '<div class="done-box" data-done-toggle hidden>'
        '<button type="button" class="done-toggle" data-done aria-pressed="false">'
        '<span class="done-check" aria-hidden="true">✓</span>'
        f'<span data-done-label>{esc(t("done_mark"))}</span>'
        '</button></div>')


def lang_switch_html(lang, built_langs, root_prefix, kind,
                     chap=None, les=None, lessons_by_lang=None):
    """Sprachumschalter. kind='page' (gleiche Lektion in anderer Sprache,
    sonst deren Sprach-Startseite) oder kind='home' (Sprach-Übersichten).

    root_prefix: relativer Pfad zur site-Wurzel von der aktuellen Seite aus
    ('../../../' auf Lektionsseiten, '../' auf Sprach-Übersichten).
    lessons_by_lang: {lang: {Lektions-Ids}} fuer Ziel-Pruefung.
    """
    label = esc(t("lang_label"))
    links = []
    for other in built_langs:
        name = html.escape(LANG_NAMES.get(other, other.upper()), quote=False)
        if other == lang:
            links.append(f'<span class="lang-current" aria-current="page" '
                         f'title="{name}">{other.upper()}</span>')
            continue
        if kind == "page":
            exists = other in (lessons_by_lang or {}) and les is not None \
                and les["id"] in lessons_by_lang[other]
            if exists:
                href = (f"{root_prefix}{other}/pages/"
                        f"{chap}/{les['id']}.html")
            else:
                href = f"{root_prefix}{other}/index.html"
        else:
            href = f"{root_prefix}{other}/index.html"
        links.append(f'<a href="{href}" hreflang="{other}" '
                     f'title="{name}">{other.upper()}</a>')
    all_href = (f"{root_prefix}index.html")
    all_link = (f'<a class="lang-all" href="{all_href}">'
                f'{esc(t("lang_all"))}</a>')
    return (f'<nav class="lang-switch" aria-label="{label}">'
            f'<span class="lang-switch-label">{label}</span> '
            + " ".join(links) + " " + all_link + "</nav>")


def ui_strings_script(lang, default_lang):
    """Laufzeit-UI-Texte als JSON fuer app.js einbetten (kein fetch,
    funktioniert per file://)."""
    payload = json.dumps(runtime_strings(lang, default_lang),
                         ensure_ascii=False).replace("</", "<\\/")
    return ('<script id="ui-strings" type="application/json">'
            + payload + "</script>")


def render_nav(chapters, current_lesson_id, current_chapter_id, base):
    """Statisches Navigations-HTML. `base` ist der relative Pfad-Prefix von
    der aktuellen Seite aus ("../../" auf Lektionsseiten, "" auf der Startseite)."""
    parts = [f'<nav class="sidebar-nav" aria-label="{esc(t("nav_aria"))}">']
    parts.append(f'<p class="sidebar-home"><a href="{base}index.html">'
                 f'{esc(t("home"))}</a></p>')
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


def render_page(cfg, lang, built_langs, lessons_by_lang,
                chap, les, chapters, prev_les, next_les):
    base = "../../"      # Sprach-Wurzel (site/<lang>/) ab Lektionsseite
    root = "../../../"   # site-Wurzel (fuer Landing + Sprachwechsel)
    media_dir = os.path.join(SITE, lang, "assets", "media")
    ctx = {"footnotes": {}, "footnote_defs": {}, "media_map": {},
           "quiz_refs": [], "lesson_dir": les["dir"], "lang": lang,
           "default_lang": cfg["default_language"], "media_dir": media_dir,
           "media_prefix": "../../"}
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
        body += (f'<section class="footnotes"><h2>'
                 f'{esc(t("footnotes_heading"))}</h2><ol>'
                 + "".join(items) + "</ol></section>")

    m_title = module_title(cfg, lang)
    breadcrumb = (
        f'<nav class="breadcrumb" aria-label="{esc(t("breadcrumb_aria"))}">'
        f'<a href="{base}index.html">{esc(m_title)}</a> / '
        f'<a href="{base}index.html#{esc(chap["id"])}">'
        f'{esc(chap["meta"].get("title", chap["id"]))}</a> / '
        f'<span aria-current="page">{esc(lesson_label(chap, les))}</span></nav>')

    lang_switch = lang_switch_html(lang, built_langs, root, "page",
                                   chap=chap["id"], les=les,
                                   lessons_by_lang=lessons_by_lang)

    prev_next = [f'<nav class="prev-next" '
                 f'aria-label="{esc(t("prevnext_aria"))}">']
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
            .replace("@@MODULE_TITLE@@", esc(m_title))
            .replace("@@SEMESTER@@", esc(semester_for(cfg, lang)))
            .replace("@@AUTHOR@@", esc(cfg.get("author", "")))
            .replace("@@BREADCRUMB@@", breadcrumb)
            .replace("@@LANGSWITCH@@", lang_switch)
            .replace("@@DONETOGGLE@@", done_box_html())
            .replace("@@NAV@@", render_nav(chapters, les["id"], chap["id"], base))
            .replace("@@BODY@@", body)
            .replace("@@PREVNEXT@@", prev_next)
            .replace("@@SOURCELABEL@@", esc(t("source_label")))
            .replace("@@SOURCE@@", esc(source))
            .replace("@@LANG@@", lang)
            .replace("@@DIRATTR@@", dir_attr_for(lang))
            .replace("@@THEME_SNIPPET@@", THEME_SNIPPET)
            .replace("@@THEME_SWITCH@@", theme_switch_html())
            .replace("@@UISTRINGS@@",
                     ui_strings_script(lang, cfg["default_language"]))
            .replace("@@MODULE_ID@@", esc(cfg["module"]["id"]))
            .replace("@@LESSON_ID@@", esc(les["id"]))
            .replace("@@PREFIX@@", base))


def render_index(cfg, lang, built_langs, chapters):
    media_dir = os.path.join(SITE, lang, "assets", "media")
    intro = ""
    vorwort_path = os.path.join(CONTENT, lang, "vorwort.md")
    if os.path.isfile(vorwort_path):
        _fm, vorwort_md = parse_frontmatter(read(vorwort_path))
        ctx = {"footnotes": {}, "footnote_defs": {}, "media_map": {},
               "quiz_refs": [], "lesson_dir": os.path.dirname(vorwort_path),
               "lang": lang, "default_lang": cfg["default_language"],
               "media_dir": media_dir, "media_prefix": ""}
        intro = render_blocks(vorwort_md.splitlines(), ctx)
        if ctx["footnote_defs"]:
            items = []
            for key in sorted(ctx["footnotes"], key=lambda k: ctx["footnotes"][k]):
                text = ctx["footnote_defs"].get(key, "")
                items.append(f'<li id="fn-{esc(key)}">{inline(text, ctx)} '
                             f'<a href="#fnref-{esc(key)}" class="fn-back">↩</a></li>')
            intro += (f'<section class="footnotes"><h2>'
                      f'{esc(t("footnotes_heading"))}</h2><ol>'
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
    m_title = module_title(cfg, lang)
    return (INDEX_TEMPLATE
            .replace("@@MODULE_TITLE@@", esc(m_title))
            .replace("@@SEMESTER@@", esc(semester_for(cfg, lang)))
            .replace("@@AUTHOR@@", esc(cfg.get("author", "")))
            .replace("@@NAV@@", render_nav(chapters, "", "", ""))
            .replace("@@LANGSWITCH@@",
                     lang_switch_html(lang, built_langs, "../", "home"))
            .replace("@@INTRO@@", intro)
            .replace("@@CHAPTERS@@", chapters_html)
            .replace("@@LITERATURE@@", literature)
            .replace("@@CHAPTERS_HEADING@@", esc(t("chapters_heading")))
            .replace("@@LANG@@", lang)
            .replace("@@DIRATTR@@", dir_attr_for(lang))
            .replace("@@THEME_SNIPPET@@", THEME_SNIPPET)
            .replace("@@THEME_SWITCH@@", theme_switch_html())
            .replace("@@UISTRINGS@@",
                     ui_strings_script(lang, cfg["default_language"]))
            .replace("@@MODULE_ID@@", esc(cfg["module"]["id"])))


def render_landing(cfg, built_langs):
    """Sprachauswahl unter site/index.html (Neutralfassung in Defaultsprache)."""
    default_lang = cfg["default_language"]
    set_strings(default_lang, default_lang)
    m_title = module_title(cfg, default_lang)
    cards = []
    for lang in built_langs:
        name = html.escape(LANG_NAMES.get(lang, lang.upper()), quote=False)
        href = f"{lang}/index.html"
        if lang == default_lang:
            badge = html.escape(t("original_badge"), quote=False)
        else:
            badge = html.escape(t("mt_badge"), quote=False)
        cards.append(
            f'<li><a class="lang-card" href="{href}" hreflang="{lang}" '
            f'lang="{lang}"><span class="lang-card-name">{name}</span>'
            f'<span class="lang-card-code">{lang.upper()}</span>'
            f'<span class="lang-badge">{badge}</span></a></li>')
    return (LANDING_TEMPLATE
            .replace("@@MODULE_TITLE@@", esc(m_title))
            .replace("@@SEMESTER@@", esc(semester_for(cfg, default_lang)))
            .replace("@@AUTHOR@@", esc(cfg.get("author", "")))
            .replace("@@LEAD@@", esc(t("landing_lead")))
            .replace("@@LANGCARDS@@", "\n".join(cards))
            .replace("@@LANG_LABEL@@", esc(t("lang_label")))
            .replace("@@NOTICE_TITLE@@", esc(t("creation_notice_title")))
            .replace("@@NOTICE_BODY@@", esc(t("creation_notice_body")))
            .replace("@@LANG@@", default_lang)
            .replace("@@THEME_SNIPPET@@", THEME_SNIPPET)
            .replace("@@THEME_SWITCH@@", theme_switch_html())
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
    parts = [f'<section class="literature" id="literatur">'
             f'<h2>{esc(t("literature_heading"))}</h2><ul>']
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
            detail.append(f"{e['edition']} {esc(t('edition_suffix'))}")
        if e.get("journal"):
            detail.append(e["journal"])
        if detail:
            bits.append(", ".join(detail))
        doi = e.get("doi") or e.get("url")
        if doi:
            if not doi.startswith("http"):
                doi = "https://doi.org/" + doi
            bits.append(f'<a href="{esc(doi)}">{esc(t("doi_link"))}</a>')
        parts.append("<li>" + " ".join(esc(b) if not b.startswith("<") else b
                                      for b in bits) + "</li>")
    # literature_note enthaelt absichtlich <code>-Markup -> unbearbeitet einsetzen
    parts.append(f"</ul><p>{t('literature_note')}</p></section>")
    return "\n".join(parts)


# --------------------------------------------------------------------------
# Manifest + Main
# --------------------------------------------------------------------------

def write_manifest(cfg, lang, chapters):
    data = {
        "module": cfg["module"],
        "default_language": cfg["default_language"],
        "language": lang,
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
    write(os.path.join(SITE, lang, "data", "manifest.json"),
          json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def git_guard():
    """Bricht ab, wenn Dateien unter site/ manuell geaendert wurden
    (AGENTS.md §9.2). Der gesamte Inhalt von site/ ist generiert; die
    handgeschriebenen Quellen liegen unter tools/site/ und werden durch Git
    selbst abgesichert."""
    res = subprocess.run(
        ["git", "-C", REPO, "status", "--porcelain", "--", "site"],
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
    default_lang = cfg["default_language"]

    # Nur Sprachen mit eigenem content/<lang>/-Verzeichnis bauen (Reihenfolge
    # aus site-config.json). Fehlt die Default-Sprache, abbrechen.
    available = [l for l in cfg.get("languages", [default_lang])
                 if os.path.isdir(os.path.join(CONTENT, l))]
    if default_lang not in available:
        print(f"ABBRUCH: content/{default_lang}/ fehlt — Default-Sprache "
              f"nicht buildbar.", file=sys.stderr)
        return 1

    built_langs = []
    lessons_by_lang = {}
    per_lang = []
    for lang in available:
        chapters = load_lang(lang)
        if not chapters:
            print(f"WARNUNG: content/{lang}/ hat keine verwertbaren Kapitel "
                  f"— Sprache wird uebersprungen.", file=sys.stderr)
            continue
        built_langs.append(lang)
        lessons_by_lang[lang] = {les["id"] for chap in chapters
                                 for les in chap["lessons"]}
        per_lang.append((lang, chapters))

    if not per_lang:
        print("Keine Kapitel in content/ gefunden.", file=sys.stderr)
        return 1

    # Sprachwechsel-Links zeigen auf die Wurzel des jeweiligen Sprachpfads;
    # bei Lektionsseiten ../../../<lang>/..., auf der Sprach-Startseite
    # ../<lang>/... bzw. "" fuer die eigene Startseite.
    for lang, chapters in per_lang:
        set_strings(lang, default_lang)
        flat = [les for chap in chapters for les in chap["lessons"]]
        write(os.path.join(SITE, lang, "index.html"),
              render_index(cfg, lang, built_langs, chapters))
        expected = {}
        for fi, les in enumerate(flat):
            prev_les = flat[fi - 1] if fi > 0 else None
            next_les = flat[fi + 1] if fi + 1 < len(flat) else None
            chap = next(c for c in chapters if c["id"] == les["chapter"])
            page = render_page(cfg, lang, built_langs, lessons_by_lang,
                               chap, les, chapters, prev_les, next_les)
            write(os.path.join(SITE, lang, "pages", chap["id"],
                               les["id"] + ".html"), page)
            expected.setdefault(chap["id"], set()).add(les["id"] + ".html")

        # Stale-Cleanup: Seiten unter site/<lang>/pages/, die im aktuellen
        # content/-Stand nicht mehr existieren, werden entfernt. Gelöschte
        # Dateien werden geloggt; git zeigt die Loeschungen im Diff.
        pages_root = os.path.join(SITE, lang, "pages")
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
                print(f"  - site/{lang}/pages/{rel}")

        write_manifest(cfg, lang, chapters)

        # Handgeschriebene Assets pro Sprache ausrollen.
        for sname, sub in (("site.css", "css"), ("app.js", "js")):
            write(os.path.join(SITE, lang, "assets", sub, sname),
                  read(os.path.join(HANDWRITTEN, sname)))

    # Sprach-Landing-Seite unter site/index.html; sie liegt in der site-Wurzel
    # und braucht daher eigene (sprachneutrale) Assets-Kopien.
    write(os.path.join(SITE, "index.html"), render_landing(cfg, built_langs))
    for sname, sub in (("site.css", "css"), ("app.js", "js")):
        write(os.path.join(SITE, "assets", sub, sname),
              read(os.path.join(HANDWRITTEN, sname)))

    # Media-Zuordnungen aus diesem Build-Lauf mergen (resolve_media hat sie in
    # MEDIA_MAP gesammelt) und dauerhaft unter site/data/media-map.json fuehren.
    media_map_path = os.path.join(SITE, "data", "media-map.json")
    existing = {}
    if os.path.isfile(media_map_path):
        existing = json.loads(read(media_map_path))
    existing.update(MEDIA_MAP)
    write(media_map_path, json.dumps(existing, ensure_ascii=False, indent=2)
          + "\n")

    for lang, chapters in per_lang:
        n = sum(len(c["lessons"]) for c in chapters)
        print(f"  {lang}: {len(chapters)} Kapitel, {n} Lektionen "
              f"-> site/{lang}/")
    print(f"Build fertig ({len(per_lang)} Sprachen) "
          f"-> {os.path.relpath(SITE, REPO)}/")
    return 0


# Sammel-Registry fuer Media-Zuordnungen (ueberschreibt pro Build-Lauf)
MEDIA_MAP = {}


if __name__ == "__main__":
    MEDIA_MAP = {}
    sys.exit(main())