---
title: Operazioni su file e operazioni su directory
chapter: 05-dateisysteme
lesson: 05-02-dateioperationen-und-verzeichnisoperationen
order: 2
machine_translated: true
---
### Operazioni su file e operazioni su directory

I sistemi operativi mettono a disposizione una serie di operazioni per interagire con file e directory.

Tra le operazioni fondamentali su file vi sono la creazione (`create`), l'eliminazione (`remove`), l'apertura (`open`), la chiusura (`close`), la lettura (`read`), la scrittura (`write`), l'aggiunta (`append`) e l'impostazione della posizione di lettura/scrittura (`seek`). Inoltre è possibile leggere e impostare attributi, rinominare file e creare riferimenti simbolici o diretti (link). Queste operazioni sono tipicamente disponibili come chiamate di sistema.

I sistemi compatibili con POSIX offrono funzioni standardizzate come `open()`, `close()`, `read()`, `write()` e `fcntl()`. Queste funzioni lavorano tipicamente in modo sincrono (a blocco), ma in implementazioni avanzate possono anche essere eseguite in modo asincrono.

Una forma particolare di accesso ai file sono i Memory Mapped Files, nei quali i file vengono mappati direttamente nella memoria virtuale, il che consente un accesso parallelo e casuale di più processi. Inoltre, in questo modo è possibile aprire e modificare file molto grandi che altrimenti non entrerebbero nella memoria principale.

Le operazioni su directory comprendono la creazione (`mkdir`), l'eliminazione (`rmdir`), l'apertura (`opendir`), la chiusura (`closedir`) e la lettura (`readdir`) di directory. Queste operazioni speciali integrano le operazioni generali sui file, poiché le directory possono a loro volta essere considerate file speciali.

:::quiz{src="05-02-dateioperationen-und-verzeichnisoperationen.quiz.json"}:::