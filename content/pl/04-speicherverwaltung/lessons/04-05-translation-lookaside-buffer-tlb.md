---
title: Bufor TLB (Translation Lookaside Buffer)
chapter: 04-speicherverwaltung
lesson: 04-05-translation-lookaside-buffer-tlb
order: 5
machine_translated: true
---
#### Bufor TLB (Translation Lookaside Buffer)

Bufor TLB (Translation Lookaside Buffer) jest specjalną pamięcią podręczną (cache) w jednostce zarządzania pamięcią (MMU), która przechowuje niedawno wykorzystywane translacje adresów wirtualnych na fizyczne. Bufor TLB znacznie przyspiesza proces translacji adresów, ponieważ może udostępniać często używane translacje bez odwołania do tablicy stron w pamięci głównej.

Bufor TLB działa według następującej zasady:

1. Przy translacji adresu najpierw sprawdzany jest bufor TLB.
2. Przy trafieniu w buforze TLB (hit) adres fizyczny jest zwracany bezpośrednio.
3. Przy nietrafieniu w buforze TLB (miss) konsultowana jest tablica stron i bufor TLB jest aktualizowany.

Efektywność bufora TLB opiera się na zasadzie lokalności, ponieważ programy mają tendencję do odwoływania się do stosunkowo małej liczby stron w krótkich odstępach czasu.

:::image{src="../media/tlb-ablauf.svg" alt="Schemat blokowy: adres wirtualny, trafienie w buforze TLB zwraca adres fizyczny bezpośrednio, przy nietrafieniu konsultowana jest tablica stron i bufor TLB jest uzupełniany" caption="Translacja TLB w przypadku trafienia i nietrafienia"}:::

### Strategie stronicowania

#### Strategie wymiany stron

Strategie wymiany określają, którą stronę należy usunąć z pamięci głównej, gdy potrzebne jest miejsce na nową stronę. Celem jest minimalizacja wskaźnika błędów stron. Niektóre ważne strategie to:

- FIFO (First-In-First-Out): zastępowana jest najstarsza strona. Łatwa do implementacji, ale często nieoptymalna.
- LRU (Least Recently Used): zastępowana jest strona, która nie była używana najdłużej. Teoretycznie bardzo efektywna, ale pracochłonna w implementacji.
- Algorytm zegara (Clock): przybliżenie LRU, łatwiejsze do implementacji. Wykorzystuje »bit referencji« dla każdej strony i symuluje wskaźnik zegara przesuwający się po stronach.
- Random: losowy wybór strony do zastąpienia. Zaskakująco skuteczny w praktyce i łatwy do implementacji.

Wybór strategii wymiany ma znaczący wpływ na wydajność systemu i musi być starannie dostosowany do wymagań i charakterystyki systemu.

#### Strategie przydziału pamięci

Strategie przydziału pamięci zajmują się pytaniem, ile ramek stron należy przydzielić każdemu procesowi. Jest to balansowanie między maksymalizacją wieloprogramowości a minimalizacją wskaźnika błędów stron. Ważne podejścia to:

- Przydział stały: każdemu procesowi przydzielana jest stała liczba ramek stron. Prosty, ale nieelastyczny.
- Przydział proporcjonalny: przydział opiera się na rozmiarze procesu. Sprawiedliwszy, ale być może nieoptymalny dla rzeczywistych wymagań.
- Model zestawu roboczego (Working Set): opiera się na założeniu, że proces może pracować efektywnie, gdy jego »zestaw roboczy« (zbiór aktualnie potrzebnych stron) znajduje się w pamięci głównej. Przydział dynamicznie dostosowuje się do potrzeb procesu.
- Częstość błędów stron (Page Fault Frequency, PFF): dostosowuje przydział na podstawie wskaźnika błędów stron procesu. Gdy wskaźnik jest zbyt wysoki, przydzielanych jest więcej ramek stron; gdy zbyt niski, ramki stron są odbierane.

Strategie te mają na celu znalezienie optymalnego balansu między zasobami systemu a wymaganiami procesów, aby maksymalizować ogólną wydajność systemu.

:::quiz{src="04-05-translation-lookaside-buffer-tlb.quiz.json"}:::
