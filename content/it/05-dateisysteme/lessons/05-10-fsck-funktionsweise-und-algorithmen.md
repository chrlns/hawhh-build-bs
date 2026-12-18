---
title: fsck - Funzionamento e algoritmi
chapter: 05-dateisysteme
lesson: 05-10-fsck-funktionsweise-und-algorithmen
order: 10
machine_translated: true
---
### fsck - Funzionamento e algoritmi

Lo strumento Unix «fsck» (File System Consistency Check) è un esempio particolarmente maturo di uno strumento per il controllo della coerenza. Il suo funzionamento può essere suddiviso in più fasi:

1. Controllo del superblock: innanzitutto il superblock viene verificato quanto alla validità e alla coerenza. In presenza di errori gravi, fsck può ricorrere a una copia di backup del superblock.

2. Blocchi liberi e I-Nodes: fsck crea due tabelle separate — una per i blocchi utilizzati in base alle informazioni degli I-Nodes e una per i blocchi liberi in base alla lista di libertà attuale. Ogni blocco dovrebbe comparire esattamente una volta in una delle due tabelle.

3. Struttura delle directory: la gerarchia delle directory viene attraversata per garantire che tutte le voci di directory siano valide e riferiscano a I-Nodes esistenti.

4. Contatori di link: il numero di Hardlink per ogni file viene verificato e confrontato con il valore memorizzato nell'I-Node.

5. Blocchi di dati: viene garantito che tutti i blocchi di dati assegnati ai file siano contrassegnati come occupati e non compaiano nella lista di libertà.

Nell'esecuzione di questi controlli possono presentarsi diverse incoerenze:

- Blocchi mancanti: se un blocco non è contrassegnato né come occupato né come libero, fsck lo aggiunge alla lista di libertà oppure crea un nuovo file nella directory «Lost+Found».
- Blocchi presenti doppiamente nella lista di libertà: fsck ripulisce la lista di libertà rimuovendo i duplicati.
- Blocchi assegnati a più file: in questo caso fsck copia il contenuto in un nuovo blocco libero e adatta di conseguenza uno degli I-Nodes interessati.

È importante tenere presente che fsck e strumenti simili, sebbene possano correggere molte incoerenze, non offrono alcuna garanzia per il completo ripristino di tutti i dati. In alcuni casi i dati possono andar perduti in modo irreparabile, in particolare se sono state danneggiate strutture critiche del file system.

I file system come ext4 o ZFS implementano tecniche aggiuntive come il journaling o il Copy-on-Write, per ridurre la probabilità di incoerenze e accelerare il ripristino. I file system con journaling registrano le modifiche prima che queste vengano effettivamente eseguite, il che consente un ripristino più rapido dopo un arresto anomalo del sistema.

:::quiz{src="05-10-fsck-funktionsweise-und-algorithmen.quiz.json"}:::