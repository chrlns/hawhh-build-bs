---
title: Nośniki danych i koncepcja bloków
chapter: 05-dateisysteme
lesson: 05-03-datentraeger-und-blockkonzept
order: 3
machine_translated: true
---
### Nośniki danych i koncepcja bloków

Systemy plików są implementowane na fizycznych nośnikach danych, takich jak dyski twarde, SSD, pamięci USB lub karty pamięci. Nośniki te udostępniają zazwyczaj liniowy obszar pamięci podzielony na bloki. Blok (czasami nazywany również sektorem) jest najmniejszą adresowalną jednostką i ma typowo rozmiar 512 bajtów lub 4 kilobajty. Adresowanie odbywa się liniowo poprzez numery bloków.

Jako najmniejszą jednostkę organizacyjną systemy plików często wykorzystują również bloki odpowiadające jednemu fizycznemu blokowi na nośniku danych lub jego wielokrotności. Bloki te nazywane są również *logicznymi* blokami.

Wybór logicznego rozmiaru bloku jest ważnym aspektem implementacji systemu plików. Zbyt duży rozmiar bloku może prowadzić do marnowania miejsca przy małych plikach, podczas gdy zbyt mały rozmiar bloku powoduje duży nakład zarządczy, w szczególności przy dużych plikach. Typowe rozmiary bloków wahają się od 1 KiB (klasyczny UNIX) do 64 KiB (MS-DOS/Windows), przy czym 4 KiB stanowi często stosowany rozmiar standardowy.

Aby efektywnie organizować pliki na nośnikach danych, systemy plików stosują różne metody alokacji. Należą do nich alokacja ciągła, alokacja za pomocą listy połączonej oraz wykorzystanie tablic alokacji plików (FAT) lub i-węzłów. Metody te umożliwiają systemowi operacyjnemu odwzorowanie logicznej struktury plików i katalogów na fizyczną strukturę bloków nośnika danych.

Implementacja systemu plików obejmuje również specjalne struktury, takie jak główny rekord startowy (MBR), partycje i superblok. MBR zawiera ważne informacje o uruchamianiu systemu i partycjonowaniu nośnika danych. Każda partycja może zawierać własny system plików, co zapewnia elastyczność w organizacji danych. Superblok systemu plików zawiera krytyczne informacje o jego strukturze i właściwościach. Często systemy plików przechowują kopie superbloku w różnych miejscach systemu plików, aby móc odtworzyć system plików w przypadku uszkodzeń sprzętowych, takich jak błędy powierzchni dysków twardych.

:::quiz{src="05-03-datentraeger-und-blockkonzept.quiz.json"}:::
