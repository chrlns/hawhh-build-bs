---
title: Główny rekord startowy (MBR) i partycje
chapter: 05-dateisysteme
lesson: 05-05-master-boot-record-und-partitionen
order: 5
machine_translated: true
---
### Główny rekord startowy (MBR) i partycje

Główny rekord startowy (MBR) jest specjalnym obszarem na początku nośnika danych, który zawiera podstawowe informacje o partycjonowaniu i procesie uruchamiania. Składa się typowo z:

- Kodu programu ładującego: wykonywalnego kodu, za pomocą którego uruchamiane jest albo jądro, albo (częściej) wydajniejsze programy ładujące system, takie jak GRUB.
- Tablicy partycji
- Sygnatury identyfikującej MBR

Partycje umożliwiają podział fizycznego nośnika danych na logiczne jednostki, z których każda może zawierać własny system plików. Pozwala to na współistnienie różnych systemów operacyjnych na jednym nośniku oraz bardziej elastyczną organizację przestrzeni dyskowej.

:::image{src="../media/plattenlayout.svg" alt="Budowa nośnika danych zorganizowanego blokowo: MBR z programem ładującym i tablicą partycji, za nim partycje i wolne obszary" caption="Nośnik danych zorganizowany blokowo: MBR, tablica partycji i partycje"}:::

Klasyczny proces uruchamiania (Legacy Boot) rozpoczyna się od BIOS-u, który wczytuje MBR i wykonuje jego kod startowy. Kod MBR identyfikuje aktywną partycję, wczytuje jej blok startowy i przekazuje kontrolę systemowi operacyjnemu zapisanemu na niej. Nowoczesne systemy wykorzystują uniwersalny interfejs firmware (UEFI): zwykle nie uruchamia się on przez MBR, lecz przez tablicę partycji GUID (GPT) i partycję systemową EFI; z względów kompatybilności UEFI może jednak uruchamiać się również z dysków MBR (CSM/»Legacy Support«).

Nowocześniejsze systemy plików, takie jak ext4 czy NTFS, opierają się na omówionych tutaj podstawowych zasadach i rozszerzają je o zaawansowane funkcje, takie jak dziennikowanie (journaling), szyfrowanie i dynamiczna alokacja i-węzłów.

:::quiz{src="05-05-master-boot-record-und-partitionen.quiz.json"}:::
