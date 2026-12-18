---
title: Translation Lookaside Buffer (TLB)
chapter: 04-speicherverwaltung
lesson: 04-05-translation-lookaside-buffer-tlb
order: 5
machine_translated: true
---
#### Translation Lookaside Buffer (TLB)

Il Translation Lookaside Buffer (TLB) è una cache speciale nella Memory Management Unit (MMU) che memorizza le traduzioni di recente utilizzo da indirizzi virtuali a indirizzi fisici. Il TLB accelera notevolmente il processo di traduzione degli indirizzi, poiché può fornire le traduzioni più utilizzate senza accedere alla tabella delle pagine nella memoria principale.

Il TLB funziona secondo il seguente principio:

1. Durante una traduzione di indirizzo si cerca prima nel TLB.
2. In caso di hit del TLB (hit), l'indirizzo fisico viene restituito direttamente.
3. In caso di miss del TLB (miss), si consulta la tabella delle pagine e il TLB viene aggiornato.

L'efficienza del TLB si basa sul principio di località, poiché i programmi tendono ad accedere a un numero relativamente piccolo di pagine in periodi brevi.

:::image{src="../media/tlb-ablauf.svg" alt="Diagramma di flusso: indirizzo virtuale, l'hit del TLB fornisce direttamente l'indirizzo fisico, in caso di miss si consulta la tabella delle pagine e il TLB viene integrato" caption="Traduzione TLB nei casi di hit e di miss"}:::

### Strategie di paging

#### Strategie di sostituzione

Le strategie di sostituzione determinano quale pagina rimuovere dalla memoria principale quando è necessario spazio per una nuova pagina. L'obiettivo è minimizzare la taxa di errori di pagina. Alcune strategie importanti sono:

- FIFO (First-In-First-Out): la pagina più vecchia viene sostituita. Semplice da implementare, ma spesso non ottimale.
- LRU (Least Recently Used): la pagina non utilizzata da più tempo viene sostituita. Teoricamente molto efficace, ma complessa da implementare.
- Algoritmo Clock: un'approssimazione di LRU, più semplice da implementare. Utilizza un «bit di riferimento» per ogni pagina e simula una lancetta d'orologio che scorre sulle pagine.
- Random: scelta casuale della pagina da sostituire. Sorprendentemente efficace in pratica e semplice da implementare.

La scelta della strategia di sostituzione ha un impatto considerevole sulle prestazioni del sistema e deve essere attentamente adattata ai requisiti e alle caratteristiche del sistema.

#### Strategie di assegnazione della memoria

Le strategie di assegnazione della memoria affrontano la questione di quanti page frame debbano essere assegnati a ogni processo. Si tratta di un compromesso tra la massimizzazione del multiprogramming e la minimizzazione della taxa di errori di pagina. Approcci importanti sono:

- Assegnazione fissa: a ogni processo viene assegnata un numero fisso di page frame. Semplice, ma poco flessibile.
- Assegnazione proporzionale: l'assegnazione si basa sulla dimensione del processo. Più equa, ma potenzialmente non ottimale per le esigenze reali.
- Modello Working Set: si basa sull'idea che un processo può lavorare in modo efficiente se il suo «Working Set» (l'insieme delle pagine attualmente necessarie) si trova nella memoria principale. L'assegnazione si adatta dinamicamente alle esigenze del processo.
- Page Fault Frequency (PFF): adatta l'assegnazione in base alla taxa di errori di pagina del processo. Se la taxa è troppo alta, vengono assegnati più page frame; se è troppo bassa, vengono sottratti page frame.

Queste strategie mirano a trovare un equilibrio ottimale tra risorse di sistema ed esigenze dei processi, per massimizzare le prestazioni complessive del sistema.

:::quiz{src="04-05-translation-lookaside-buffer-tlb.quiz.json"}:::