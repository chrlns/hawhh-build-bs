---
title: Strategie contro i deadlock
chapter: 03-synchronisation
lesson: 03-18-strategien-gegen-deadlocks
order: 18
machine_translated: true
---
### Strategie contro i deadlock

Esistono quattro principali strategie nel trattamento dei deadlock.

#### Prevenzione del deadlock

Questa strategia mira a rendere strutturalmente impossibile almeno una delle quattro condizioni necessarie per i deadlock:

- **Eliminazione della mutua esclusione:** ciò spesso non è possibile, poiché molte risorse richiedono un accesso esclusivo.
- **Prevenzione del «hold and wait»:** i processi devono richiedere tutte le risorse necessarie in una volta sola. Ciò può portare a un uso inefficiente delle risorse.
- **Introduzione della sottrazione:** le risorse possono essere sottratte forzatamente ai processi. Ciò non è praticabile per molti tipi di risorse.
- **Evitazione dell'attesa circolare:** le risorse vengono richieste in una sequenza fissa. Ciò può limitare la flessibilità del sistema, ma è spesso l'unico modo praticabile in fase di programmazione.

#### Evitamento del deadlock

Con questa strategia il sistema viene monitorato continuamente, per assicurarsi che non entri mai in uno stato insicuro che potrebbe portare a un deadlock. Un algoritmo noto a questo scopo è l'algoritmo del banchiere di Dijkstra:

- L'algoritmo verifica, a ogni richiesta di risorsa, se l'assegnazione porterebbe a uno stato insicuro.
- Uno stato è considerato sicuro se esiste una sequenza in cui tutti i processi possono soddisfare le loro richieste massime di risorse e terminare.
- Le risorse vengono assegnate solo se lo stato risultante è sicuro.

L'algoritmo del banchiere richiede però la conoscenza anticipata delle richieste massime di risorse di tutti i processi, cosa che in pratica spesso non è disponibile.

#### Rilevamento e risoluzione del deadlock

Questa strategia consente il verificarsi dei deadlock, ma cerca di rilevarli e di risolverli:

- **Rilevamento:** il sistema viene analizzato periodicamente o al sospetto di un deadlock, spesso con l'ausilio di grafi di allocazione delle risorse o di varianti dell'algoritmo del banchiere.
- **Risoluzione:** dopo il rilevamento di un deadlock possono essere adottate varie misure:
  - Interruzione di uno o più processi coinvolti
  - Sottrazione forzata di risorse
  - Rollback dei processi a un precedente stato sicuro

#### Euristiche dei sistemi operativi

Nella pratica, molti sistemi operativi utilizzano approcci euristici per evitare i deadlock o ridurne al minimo gli effetti:

- Limitazione temporale delle occupazioni di risorse
- Prioritizzazione dei processi
- Uso di gestori di risorse (ad es. spooling per le stampanti)
- Verifica regolare e terminazione dei processes bloccati da lungo tempo

Queste euristiche non offrono una garanzia contro i deadlock, ma possono essere efficaci in molti scenari pratici.

In sintesi, si può dire che la scelta della strategia contro i deadlock dipende dai requisiti specifici e dalle caratteristiche del sistema. Mentre la prevenzione e l'evitamento del deadlock possono essere preferiti nei sistemi critici per la sicurezza, in molte applicazioni generali gli approcci euristici sono spesso più praticabili grazie alla loro flessibilità e al minor overhead.

:::quiz{src="03-18-strategien-gegen-deadlocks.quiz.json"}:::