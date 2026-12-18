---
title: Proceshiërarchieën
chapter: 02-prozesse
lesson: 02-04-prozesshierarchien
order: 4
machine_translated: true
---
### Proceshiërarchieën

In Unix-systemen vormen processen een hiërarchische structuur. Elk proces heeft een unieke proces-ID (PID) en is, met uitzondering van het init-proces (PID 1 of 0), het kind van een ander proces. Deze ouder-kindrelatie blijft tijdens de volledige levensduur van de processen bestaan. De proceshiërarchie in Unix begint met het init-proces, dat tijdens de systeeminitialisatie als eerste proces wordt gestart. Alle andere processen zijn directe of indirecte nakomelingen van dit init-proces. Deze hiërarchie maakt een gestructureerd beheer van processen mogelijk en ondersteunt concepten zoals procesgroepen.

Maar wat gebeurt er met de kindprocessen wanneer een ouderproces wordt beëindigd? Dit is geen probleem: wanneer een ouderproces wordt beëindigd, worden zijn kindprocessen doorgaans aan het init-proces toegewezen.

### Procesbeëindiging

De beëindiging van een proces, ook wel procesbeëindiging genoemd, kan om verschillende redenen gebeuren. In principe maakt men onderscheid tussen vrijwillige en onvrijwillige beëindiging. Een vrijwillige beëindiging treedt op wanneer een proces zijn taak met succes heeft afgerond of wanneer het zelf een fout heeft ontdekt en zich daarop beëindigt. Onvrijwillige beëindiging kan door het besturingssysteem worden veroorzaakt wegens ernstige fouten (bijv. geheugenontoegangsverkrachtingen) of door andere processen via speciale systeemoproepen (zoals `kill`[^fn1] in UNIX of `TerminateProcess`[^fn2] in Windows). Bij de beëindiging van een proces worden alle door het proces bezette bronnen vrijgegeven, inbegrepen het hoofdgeheugen, open bestanden en I/O-buffers. Het besturingssysteem zorgt ervoor dat alle kindprocessen van het beëindigde proces ofwel worden beëindigd of aan een ander proces (typischerwijze aan het init-proces) worden toegewezen, om weesprocessen te vermijden.


[^fn1]: https://man7.org/linux/man-pages/man2/kill.2.html
[^fn2]: https://learn.microsoft.com/de-de/windows/win32/api/processthreadsapi/nf-processthreadsapi-terminateprocess

:::quiz{src="02-04-prozesshierarchien.quiz.json"}:::