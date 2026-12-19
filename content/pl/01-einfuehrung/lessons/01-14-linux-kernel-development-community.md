---
title: Społeczność deweloperów jądra Linuksa
chapter: 01-einfuehrung
lesson: 01-14-linux-kernel-development-community
order: 14
machine_translated: true
---
### Społeczność deweloperów jądra Linuksa

Jednym z wówczas najbardziej godnych uwagi aspektów Linuksa była jego społeczność deweloperska. Otwarty proces rozwoju jądra Linuksa jest przykładem wzorcowym udanego rozwoju open source i współpracy rozproszonej oraz ogólnie pobudził społeczność open source. Również system kontroli wersji Git powstał początkowo do rozwoju jądra Linuksa (Linus Torvalds miał też tutaj palce w tym zamieszaniu).

Aktualne źródła Linuksa są dostępne pod adresem [https://www.kernel.org](https://www.kernel.org), a komunikacja społeczności odbywa się głównie przez listę mailingową Linux Kernel Mailing List (lkml). Baza kodu jest podzielona na podsystemy, z których każdy ma własnego opiekuna (maintainer). Ta struktura jest zorganizowana hierarchicznie, z Linusem Torvaldsem na czele jako ostateczną instancją decyzyjną w sprawie zmian w jądrze.

To połączenie wydajności technicznej i rozwoju społecznościowego czyni z Linuksa interesujący obiekt badań dla każdego, kto zajmuje się systemami operacyjnymi. Wciela w sobie wiele z zasad i koncepcji, które będziemy tutaj omawiać, i jednocześnie oferuje praktyczny wgląd w wyzwania i rozwiązania nowoczesnego rozwoju systemów operacyjnych. Dla nas wystarczający powód, by w trakcie dokumentu wielokrotnie odwoływać się do Linuksa jako do praktycznego przykładu.

:::info{title="Jaki język programowania?"}
Pytanie, w jakim języku programowania tworzone są jądra systemowe, można dość szybko odpowiedzieć: prawie zawsze C, z odrobiną assemblera.

Istnieją eksperymentalne systemy operacyjne, które próbują na przykład integrować Javę z jądrem, jednak praktyczna przydatność tego rozwiązania jest wątpliwa. Interesujące są podejścia, które wykorzystują względnie nowy język programowania Rust, który jest całkiem zgodny z modułami C. Linus Torvalds zapowiedział, że zaakceptuje kod Rust w jądrze Linuksa.

Można przypuszczać, że Rust w dłuższej perspektywie zastąpi język C jako główny język do tworzenia systemów.
:::

:::quiz{src="01-14-linux-kernel-development-community.quiz.json"}:::
