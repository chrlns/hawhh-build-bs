---
title: Ausgabegeräte
chapter: 06-eingabeausgabe
lesson: 06-06-ausgabegeraete
order: 6
---
### Ausgabegeräte

Ausgabegeräte sind die primäre Schnittstelle zwischen Computer und Benutzer. Wir betrachten hier sowohl textbasierte als auch grafische Ausgabemethoden.

#### Textmodus-Ausgabe

Der Textmodus ist eine grundlegende Form der Ausgabe, die auch heute noch in vielen Systemen, insbesondere während des Bootvorgangs oder in Konsolenumgebungen, verwendet wird. Auf x86-PCs wird typischerweise der VGA Mode 3 verwendet, der eine Auflösung von 80x25 Zeichen bietet.

Der Textmodus-Bildschirmspeicher ist in der Regel ein linearer Puffer, der bei x86-Systemen ab der Adresse 0xB8000 beginnt. Jedes Zeichen wird durch zwei Bytes repräsentiert: ein Byte für den ASCII-Code und ein Byte für Attribute wie Vorder- und Hintergrundfarbe.

#### Grafische Benutzeroberflächen

Moderne Betriebssysteme verwenden überwiegend grafische Benutzeroberflächen (GUIs). Diese basieren auf dem Konzept des Framebuffers, einem linearen Speicherbereich, in dem jedes Pixel durch seine Farbwerte repräsentiert wird. Der Framebuffer wird dabei per MMIO in den virtuellen Adressraum eingeblendet und kann mit normalen Kopieroperationen beschrieben werden.

Ein typisches Farbschema ist RGB, bei dem jedes Pixel durch drei Byte (für Rot, Grün und Blau) dargestellt wird. Der Framebuffer wird periodisch in den Grafikspeicher der Grafikkarte kopiert, um die Anzeige zu aktualisieren.

Komplexere GUI-Systeme wie das X-Window-System bieten zusätzliche Abstraktionsebenen, die es mehreren Anwendungen ermöglichen, gleichzeitig auf den Bildschirm zu zeichnen, ohne sich gegenseitig zu beeinflussen.

#### Grafikkarten und ihre Architektur

Moderne Grafikkarten sind hochkomplexe Systeme, die weit über die einfache Pixeldarstellung hinausgehen. Sie sind verantwortlich für:

- Rendering von 2D- und 3D-Grafiken
- Ausführung von SIMD-Berechnungen, insbesondere für Shader in 3D-Anwendungen oder für Training und Inferenz von KI-Modellen
- Hardware-beschleunigte Video-Codierung und -Decodierung

Die Programmierung von Grafikkarten erfolgt über spezialisierte APIs wie OpenGL, Vulkan oder DirectX. Diese Schnittstellen abstrahieren die komplexe Hardware-Architektur und ermöglichen es Entwicklern, die Leistungsfähigkeit moderner GPUs effizient zu nutzen. Vulkan ist dabei nur eine sehr dünne Abstraktionsschicht und ermöglicht (und erzwingt) einen sehr feingranularen Zugriff auf die Hardware.

Die Integration von Grafikkarten in das Betriebssystem geht weit über das traditionelle Konzept von Block- oder Character-Devices hinaus. Moderne Grafikbeschleuniger verfügen neben dem Videospeicher auch über eigene Hilfsprozessoren, auf denen speziell angepasste Betriebssysteme laufen.

:::quiz{src="06-06-ausgabegeraete.quiz.json"}:::
