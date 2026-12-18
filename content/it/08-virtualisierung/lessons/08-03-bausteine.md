---
title: Componenti tecnici della virtualizzazione
chapter: 08-virtualisierung
lesson: 08-03-bausteine
order: 3
machine_translated: true
---
### CPU virtuale

Una CPU virtuale (VCPU) rappresenta uno stato CPU per una VM. Durante il context switch, il VMM passa dal processo VM a uno stato VCPU. Una VCPU per VM significa che per ogni VM funziona un processo VM sull'host.

### Trap-and-Emulate

Trap-and-Emulate è un meccanismo che consente a una VM di eseguire codice in modalità kernel per il proprio sistema guest. Il processo VM funziona tipicamente in modalità utente dell'host. Quando la VM esegue codice privilegiato che richiede la modalità kernel fisica, ciò provoca sull'host un errore che viene intercettato tramite un trap nel VMM. Il VMM emula quindi l'istruzione privilegiata e aggiorna la VCPU.

### Binary Translation

La Binary Translation è un metodo con cui il VMM sostituisce le istruzioni privilegiate del sistema guest con istruzioni non privilegiate che modificano lo stato della VCPU come desiderato. A questo scopo il VMM deve anticipare l'esecuzione della VCPU. Il caching può qui migliorare le prestazioni.

### Nested Page Tables (NPT)

Le Nested Page Tables, note anche come Second Level Address Translation (SLAT), sono un metodo con cui la CPU supporta un ulteriore livello di paginazione, trasparente per i sistemi guest. Senza supporto della CPU vengono denominate Shadow Page Tables. Con supporto della CPU vengono denominate Extended Page Tables (EPT).

:::quiz{src="08-03-bausteine.quiz.json"}:::