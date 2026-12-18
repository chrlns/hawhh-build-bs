---
title: Bestandsoperaties en mapoperaties
chapter: 05-dateisysteme
lesson: 05-02-dateioperationen-und-verzeichnisoperationen
order: 2
machine_translated: true
---
### Bestandsoperaties en mapoperaties

Besturingssystemen bieden een reeks operaties aan om met bestanden en mappen te interageren.

Tot de fundamentele bestandsoperaties behoren aanmaken (`create`), wissen (`remove`), openen (`open`), sluiten (`close`), lezen (`read`), schrijven (`write`), aanhangen (`append`) en het instellen van de lees-/schrijfpositie (`seek`). Daarnaast kunnen attributen gelezen en gezet worden, bestanden hernoemd worden en symbolische of directe verwijzingen (links) gemaakt worden. Deze operaties staan typischerwijs beschikbaar als systeemoproepen (system calls).

POSIX-compatibele systemen bieden gestandaardiseerde functies zoals `open()`, `close()`, `read()`, `write()` en `fcntl()` aan. Deze functies werken typischerwijs synchroon (blokkerend), maar kunnen in uitgebreide implementaties ook asynchroon uitgevoerd worden.

Een bijzondere vorm van bestands_toegang vormen de Memory Mapped Files, waarbij bestanden direct in het virtuele geheugen worden gemapt, wat een parallelle en willekeurige toegang van meerdere processen mogelijk maakt. Bovendien kunnen op deze wijze zeer grote bestanden geopend en bewerkt worden die anders niet in het hoofdgeheugen zouden passen.

Mapoperaties omvatten het aanmaken (`mkdir`), wissen (`rmdir`), openen (`opendir`), sluiten (`closedir`) en lezen (`readdir`) van mappen. Deze specifieke operaties vullen de algemene bestandsoperaties aan, omdat mappen in laatste instantie ook als speciale bestanden beschouwd kunnen worden.

:::quiz{src="05-02-dateioperationen-und-verzeichnisoperationen.quiz.json"}:::