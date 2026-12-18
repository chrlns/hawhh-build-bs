---
title: Fondamenti del software di I/O
chapter: 06-eingabeausgabe
lesson: 06-04-io-software
order: 4
machine_translated: true
---
Il software di input e output costituisce un'interfaccia tra l'hardware e i programmi applicativi in un sistema operativo. Esso astrae la complessità dell'hardware sottostante e offre un'interfaccia uniforme ai programmi applicativi, garantendo al contempo un uso efficiente delle risorse.

### Obiettivi e strati del software di I/O

Gli obiettivi principali del software di I/O comprendono:

- fornire un'interfaccia uniforme all'hardware, per semplificare la programmazione
- gestione efficiente delle risorse e possibilità di accessi paralleli
- garanzia degli aspetti di sicurezza
- ottimizzazione dell'utilizzo dei dispositivi, con la contemporanea riduzione del carico su risorse centrali come CPU e memoria

Il software di I/O è suddiviso in più strati, ciascuno dei quali svolge compiti specifici e si appoggia sugli strati sottostanti. Una tipica architettura a strati potrebbe essere la seguente:

Dal basso verso l'alto:
1. Livello hardware (dispositivi fisici e controller)
2. Interrupt handler
3. Driver
4. Software di I/O indipendente dal dispositivo
5. Processi utente e applicazioni

:::image{src="../media/io-schichten.svg" alt="Modello a strati del software di I/O: applicazione, strato indipendente dal dispositivo, driver, controller, dispositivo fisico" caption="Gli strati del software di I/O dall'alto verso il basso"}:::

### Interrupt e relativo trattamento

Gli interrupt sono interruzioni asincrone del normale flusso di esecuzione della CPU e rivestono un ruolo centrale nella gestione efficiente delle operazioni di I/O. Lo svolgimento del trattamento di un interrupt comprende tipicamente le seguenti fasi:

1. Un dispositivo segnala un interrupt tramite il Programmable Interrupt Controller (PIC).
2. La CPU interrompe l'esecuzione corrente e salva il proprio stato.
3. L'interrupt handler corrispondente viene eseguito.
4. Al termine del trattamento, lo stato della CPU viene ripristinato.
5. L'esecuzione normale riprende.

Gli interrupt consentono al sistema operativo di reagire rapidamente agli eventi, senza dover sondare costantemente lo stato dei dispositivi (polling).

### Driver

I driver sono componenti software speciali che fungono da interfaccia tra il sistema operativo e dispositivi hardware specifici. I loro compiti principali sono:

- inizializzazione del dispositivo di I/O all'avvio (boot) del sistema
- preparazione e attivazione delle operazioni di I/O
- reazione agli interrupt dei dispositivi
- gestione degli errori

I driver possono essere implementati come processi propri o come funzioni interne del sistema operativo. La loro integrazione nel sistema operativo può avvenire mediante l'integrazione nel kernel, il caricamento all'avvio del sistema o il caricamento dinamico a runtime.

In Linux i driver sono spesso implementati come moduli del kernel. Un simile modulo può essere caricato nel kernel in esecuzione con i comandi `insmod` o `modprobe`.

### Concetto UNIX di I/O

Il concetto UNIX di I/O si caratterizza per semplicità e coerenza. Caratteristiche essenziali sono:

- integrazione di tutti i dispositivi nel file system come *special file* (nella directory `/dev/`)
- utilizzo di funzioni standard come `open()`, `close()`, `read()`, `write()` per l'accesso ai dispositivi
- funzione aggiuntiva `ioctl()` per operazioni specifiche del dispositivo
- accesso tramite inode speciali con Major e Minor Device Number per l'identificazione del tipo e dell'istanza del dispositivo

:::quiz{src="06-04-io-software.quiz.json"}:::