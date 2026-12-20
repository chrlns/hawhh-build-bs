---
title: Pamięć wirtualna
chapter: 04-speicherverwaltung
lesson: 04-03-virtueller-speicher
order: 3
machine_translated: true
---
Pamięć wirtualna jest ważnym pojęciem we współczesnych systemach operacyjnych, które zapewnia abstrakcję fizycznej pamięci głównej. Umożliwia wykonywanie programów większych niż dostępna fizyczna pamięć główna, odsprzęgając przestrzeń adresową procesu od pamięci fizycznej. Podstawowa zasada polega na utrzymywaniu w pamięci głównej tylko aktualnie potrzebnych części programu, a pozostałych na nośniku pamięci wtórnej, zazwyczaj dysku SSD/HDD.

Główne zalety pamięci wirtualnej:

- Większe przestrzenie adresowe: programy mogą wykorzystywać większą przestrzeń adresową, niż fizycznie istnieje.
- Uproszczone programowanie: programiści nie muszą martwić się zarządzaniem ograniczoną pamięcią fizyczną.
- Lepszy multitasking: więcej procesów może być jednocześnie utrzymywanych w pamięci.
- Ochrona: każdy proces otrzymuje własną wirtualną przestrzeń adresową, co poprawia izolację, a tym samym bezpieczeństwo.

Implementacja pamięci wirtualnej opiera się na podziale pamięci na małe jednostki, które mogą być wymieniane między pamięcią główną a pamięcią wtórną. Dwie główne metody to stronicowanie (paging) i segmentacja, przy czym w nowoczesnych systemach dominuje stronicowanie ze względu na elastyczność i efektywność.

### Stronicowanie (paging)

Stronicowanie (paging) to metoda zarządzania pamięcią, w której pamięć wirtualna i fizyczna dzielona jest na bloki jednakowej wielkości. Bloki te nazywane są w pamięci wirtualnej »stronami« (pages), a w pamięci fizycznej »ramkami stron« (page frames). Typowe rozmiary stron to 4 KiB, 8 KiB lub 16 KiB, przy czym nowoczesne systemy mogą również obsługiwać większe strony.

System stronicowania zarządza odwzorowaniem stron wirtualnych na ramki fizyczne. Gdy proces odwołuje się do adresu wirtualnego, który nie znajduje się w pamięci głównej, występuje błąd strony (page fault). System operacyjny wczytuje wtedy potrzebną stronę z dysku do pamięci głównej, być może wypierając inną stronę.

#### Odwzorowanie adresów wirtualnych na rzeczywiste

Odwzorowanie adresów wirtualnych na fizyczne jest istotnym aspektem systemu stronicowania. Adres wirtualny składa się z dwóch części:

- Numer strony: identyfikuje stronę wirtualną
- Offset: pozycja w ramach strony

Przeliczenie odbywa się w kilku krokach:

1. Wyodrębnienie numeru strony z adresu wirtualnego
2. Wyszukanie odpowiadającego numeru ramki strony w tablicy stron
3. Połączenie numeru ramki strony z offsetem w celu utworzenia adresu fizycznego

:::image{src="../media/paging-adressuebersetzung.svg" alt="Schemat translacji adresów przy stronicowaniu: adres wirtualny na numer strony i offset, wyszukanie w tablicy stron, połączenie w adres fizyczny" caption="Translacja adresów przy stronicowaniu: numer strony przez tablicę stron, offset przejęty bez zmian"}:::

*[w przygotowaniu]*
