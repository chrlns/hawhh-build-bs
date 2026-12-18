---
title: Tecniche di accesso
chapter: 06-eingabeausgabe
lesson: 06-03-zugriffstechniken
order: 3
machine_translated: true
---
### Tecniche di accesso

Per l'accesso ai dispositivi di I/O e ai rispettivi controller esistono diverse tecniche, che si differenziano per efficienza e complessità. I tre metodi principali sono l'accesso basato su porte, il Memory-Mapped I/O e il Direct Memory Access (DMA).

#### Accesso basato su porte

Nell'accesso basato su porte, noto anche come Programmed I/O, la CPU utilizza istruzioni speciali per accedere ai registri del controller. Questo metodo sfrutta un spazio degli indirizzi di I/O separato, distinto da quello della memoria principale. Le istruzioni tipiche sono `in` per la lettura e `out` per la scrittura dei dati.

Un esempio in assembler x86 potrebbe essere il seguente:

```
mov ecx, 4
loop: jz end
  in eax, 0x10  # Lese 32 Bit von Port 16 (0x10)
  mov [ebx], eax
  add ebx, 1
  sub ecx, 1
  jmp loop
end:
```

Questo codice legge 12 byte (4 x 32 bit) da una porta di I/O. L'accesso basato su porte è relativamente semplice da implementare, ma richiede molto lavoro della CPU.

#### Memory-Mapped I/O

Con il Memory-Mapped I/O i registri e la memoria del controller vengono mappati nello spazio degli indirizzi della memoria virtuale. Ciò consente di accedere ai dispositivi di I/O con le stesse istruzioni utilizzate per gli normali accessi alla memoria. Il vantaggio risiede nel trattamento uniforme delle operazioni di memoria e di I/O, il che semplifica la programmazione e migliora potenzialmente le prestazioni.

Proprio per i dispositivi che dispongono di aree di memoria proprie, ad esempio le schede grafiche con la loro memoria video, l'accesso avviene tramite MMIO.

#### Direct Memory Access (DMA)

Il DMA è una tecnica avanzata che consente di trasferire grandi quantità di dati direttamente tra dispositivi di I/O e memoria principale, senza impegnare la CPU per ogni singolo trasferimento. Con questo metodo il sistema operativo fornisce al controller DMA l'indirizzo iniziale e la dimensione dell'area di memoria principale interessata. Il controller DMA controlla quindi autonomamente il trasferimento dei dati tra il controller del dispositivo e la memoria principale.

Al termine dell'operazione il controller DMA inform il sistema operativo del fine del trasferimento mediante un interrupt. Il DMA è particolarmente efficiente per il trasferimento di grandi quantità di dati, poiché alleggerisce il carico della CPU e consente l'elaborazione parallela.

La scelta della tecnica di accesso appropriata dipende da vari fattori, come il tipo di dispositivo, la velocità di trasferimento richiesta e l'architettura di sistema. I sistemi operativi moderni implementano spesso una combinazione di queste tecniche per ottimizzare l'efficienza delle operazioni di I/O e utilizzare al meglio le risorse di sistema.

:::quiz{src="06-03-zugriffstechniken.quiz.json"}:::