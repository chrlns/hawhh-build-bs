---
title: Uitvoerapparaten
chapter: 06-eingabeausgabe
lesson: 06-06-ausgabegeraete
order: 6
machine_translated: true
---
### Uitvoerapparaten

Uitvoerapparaten zijn de primaire interface tussen computer en gebruiker. We beschouwen hier zowel tekstgebaseerde als grafische uitvoermethoden.

#### Tekstmode-uitvoer

De tekstmode is een grondvorm van uitvoer die ook vandaag de dag nog in veel systemen, met name tijdens het opstarten (boot) of in console-omgevingen, wordt gebruikt. Op x86-pc's wordt doorgaans de VGA Mode 3 gebruikt, die een resolutie van 80x25 tekens biedt.

Het tekstmode-schermgeheugen is doorgaans een lineaire buffer die bij x86-systemen vanaf adres 0xB8000 begint. Elk teken wordt gerepresenteerd door twee bytes: één byte voor de ASCII-code en één byte voor attributen zoals voor- en achtergrondkleur.

#### Grafische gebruikersomgevingen

Moderne besturingssystemen gebruiken overwegend grafische gebruikersomgevingen (GUI's). Deze zijn gebaseerd op het concept van de framebuffer, een lineair geheugengebied waarin elk pixel wordt gerepresenteerd door zijn kleurwaarden. De framebuffer wordt daarbij via MMIO in de virtuelle adresruimte gemapt en kan met normale kopieeroperaties worden beschreven.

Een typisch kleurenschema is RGB, waarbij elk pixel wordt weergegeven door drie bytes (voor rood, groen en blauw). De framebuffer wordt periodiek naar het grafisch geheugen van de grafische kaart gekopieerd om de display te vernieuwen.

Complexere GUI-systemen zoals het X-Window-systeem bieden aanvullende abstractieniveaus die meerdere applicaties toelaten om gelijktijdig op het scherm te tekenen, zonder elkaar te beïnvloeden.

#### Grafische kaarten en hun architectuur

Moderne grafische kaarten zijn hochcomplexe systemen die ver buiten de eenvoudige pixeldisplay reiken. Zij zijn verantwoordelijk voor:

- Rendering van 2D- en 3D-grafieken
- Uitvoering van SIMD-berekeningen, met name voor shaders in 3D-toepassingen of voor training en inferentie van KI-modellen
- Hardware-versnelde video-codering en -decodering

De programmering van grafische kaarten gebeurt via gespecialiseerde API's zoals OpenGL, Vulkan of DirectX. Deze interfaces abstractëren de complexe hardware-architectuur en stellen ontwikkelaars in staat om de kracht van moderne GPU's efficiënt te benutten. Vulkan is daarbij slechts een zeer dunne abstractielaag en maakt (en afdwingt) een zeer fijnmazige toegang tot de hardware.

De integratie van grafische kaarten in het besturingssysteem gaat ver buiten het traditionele concept van Block- of Character-Devices. Moderne grafische versnellers bezitten naast het videogeheugen ook eigen hulpprocessoren waarop specifiek aangepaste besturingssystemen draaien.

:::quiz{src="06-06-ausgabegeraete.quiz.json"}:::