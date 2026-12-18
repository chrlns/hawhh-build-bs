---
title: Linux Kernel Development Community
chapter: 01-einfuehrung
lesson: 01-14-linux-kernel-development-community
order: 14
machine_translated: true
---
### Linux Kernel Development Community

Uno degli aspetti più degni di nota di Linux di quel tempo è la sua comunità di sviluppo. Il processo di sviluppo aperto del kernel Linux è un esempio lampante di sviluppo open-source di successo e collaborazione distribuita e ha nel complesso ispirato la comunità open-source. Anche il sistema di gestione delle versioni Git nacque inizialmente per lo sviluppo del kernel Linux (Linus Torvalds c'aveva anche messo lo zampino qui).

Le attuali sorgenti di Linux sono disponibili all'indirizzo [https://www.kernel.org](https://www.kernel.org) e la comunicazione della comunità avviene principalmente tramite la Linux Kernel Mailing List (lkml). La base di codice è suddivisa in sottostemi, dove ogni sottostema ha un proprio manutentore. Questa struttura è organizzata gerarchicamente, con Linus Torvalds in cima come istanza ultima di decisione per le modifiche al kernel.

Questa combinazione di capacità tecnica e sviluppo comunitario rende Linux un oggetto di studio interessante per chiunque si occupi di sistemi operativi. Esso incorpora molti dei principi e dei concetti che tratteremo qui e offre al tempo stesso sguardi pratici sulle sfide e sulle soluzioni dello sviluppo moderno dei sistemi operativi. Per noi un buon motivo per richiamare Linux ripetutamente come esempio pratico nel corso del documento.

:::info{title="Quale linguaggio di programmazione?"}
La domanda su in quale linguaggio di programmazione vengono creati i kernel di sistema operativo può trovare risposta piuttosto rapidamente: quasi sempre C, con un po' di assembly.

Esistono sistemi operativi sperimentali che, ad esempio, tentano di integrare Java nel kernel, ma l'idoneità pratica qui è discutibile. Più interessanti sono gli approcci che utilizzano il relativamente nuovo linguaggio di programmazione Rust, che è compatibile piuttosto bene con i moduli C. Linus Torvalds ha annunciato che accetterà codice Rust nel kernel Linux.

Si può presumere che Rust sostituirà a lungo termine il linguaggio C come linguaggio principale per lo sviluppo di sistemi.
:::

:::quiz{src="01-14-linux-kernel-development-community.quiz.json"}:::