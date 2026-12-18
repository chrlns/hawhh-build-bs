---
title: Dispositivi di output
chapter: 06-eingabeausgabe
lesson: 06-06-ausgabegeraete
order: 6
machine_translated: true
---
### Dispositivi di output

I dispositivi di output sono l'interfaccia primaria tra il calcolatore e l'utente. Qui consideriamo sia i metodi di output basati su testo sia quelli grafici.

#### Output in modalità testuale

La modalità testuale è una forma di output fondamentale, tuttora utilizzata in molti sistemi, in particolare durante il processo di avvio (boot) o in ambienti a console. Sui PC x86 viene tipicamente utilizzato il VGA Mode 3, che offre una risoluzione di 80x25 caratteri.

La memoria video in modalità testuale è di norma un buffer lineare che, nei sistemi x86, inizia all'indirizzo 0xB8000. Ogni carattere è rappresentato da due byte: un byte per il codice ASCII e un byte per attributi come il colore di sfondo e di primo piano.

#### Interfacce grafiche

I sistemi operativi moderni utilizzano prevalentemente interfacce grafiche (GUI). Queste si basano sul concetto di framebuffer, un'area di memoria lineare in cui ogni pixel è rappresentato dai suoi valori di colore. Il framebuffer viene mappato nello spazio degli indirizzi virtuali tramite MMIO e può essere scritto con normali operazioni di copia.

Uno schema colori tipico è RGB, in cui ogni pixel è rappresentato da tre byte (per rosso, verde e blu). Il framebuffer viene periodicamente copiato nella memoria grafica della scheda grafica, per aggiornare la visualizzazione.

Sistemi GUI più complessi come il X-Window-System offrono livelli di astrazione aggiuntivi, che consentono a più applicazioni di disegnare contemporaneamente sullo schermo senza influenzarsi a vicenda.

#### Schede grafiche e loro architettura

Le moderne schede grafiche sono sistemi altamente complessi, che vanno ben oltre la semplice rappresentazione dei pixel. Sono responsabili di:

- rendering di grafiche 2D e 3D
- esecuzione di calcoli SIMD, in particolare per shader in applicazioni 3D o per l'addestramento e l'inferenza di modelli di IA
- codifica e decodifica video accelerate dall'hardware

La programmazione delle schede grafiche avviene tramite API specializzate come OpenGL, Vulkan o DirectX. Queste interfacce astraggono l'architettura hardware complessa e consentono agli sviluppatori di sfruttare in modo efficiente le capacità delle GPU moderne. Vulkan è una strato di astrazione molto sottile e consente (e impone) un accesso molto granulare all'hardware.

L'integrazione delle schede grafiche nel sistema operativo va ben oltre il concetto tradizionale di Block o Character Device. I moderni acceleratori grafici dispongono, oltre alla memoria video, anche di processori ausiliari propri, sui quali girano sistemi operativi appositamente adattati.

:::quiz{src="06-06-ausgabegeraete.quiz.json"}:::