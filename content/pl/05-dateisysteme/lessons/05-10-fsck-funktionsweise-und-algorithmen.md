---
title: fsck – zasada działania i algorytmy
chapter: 05-dateisysteme
lesson: 05-10-fsck-funktionsweise-und-algorithmen
order: 10
machine_translated: true
---
### fsck – zasada działania i algorytmy

Narzędzie Uniksowe »fsck« (File System Consistency Check) jest szczególnie dopracowanym przykładem narzędzia do sprawdzania spójności. Jego działanie można podzielić na kilka faz:

1. Sprawdzanie superbloku: Najpierw superblok jest sprawdzany pod kątem poprawności i spójności. W przypadku poważnych błędów fsck może sięgnąć po kopię zapasową superbloku.

2. Wolne bloki i i-węzły: fsck tworzy dwie osobne tablice – jedną dla zajętych bloków na podstawie informacji o i-węzłach i jedną dla wolnych bloków na podstawie aktualnej listy wolnych bloków. Każdy blok powinien występować dokładnie raz w jednej z tych tablic.

3. Struktura katalogów: Przeszukuje się hierarchię katalogów, aby upewnić się, że wszystkie wpisy katalogów są prawidłowe i wskazują na istniejące i-węzły.

4. Liczniki linków: Sprawdzana jest liczba twardych linków dla każdego pliku i porównywana z wartością zapisaną w i-węźle.

5. Bloki danych: Zapewnia się, że wszystkie bloki danych przypisane do plików są oznaczone jako zajęte i nie pojawiają się na liście wolnych bloków.

Podczas przeprowadzania tych testów mogą wystąpić różne niespójności:

- Brakujące bloki: Jeśli blok nie jest oznaczony ani jako zajęty, ani jako wolny, fsck dodaje go do listy wolnych bloków lub tworzy nowy plik w katalogu lost+found.
- Bloki występujące podwójnie na liście wolnych bloków: fsck porządkuje listę wolnych bloków, usuwając duplikaty.
- Bloki przypisane kilku plikom: W tym przypadku fsck kopiuje zawartość do nowego wolnego bloku i odpowiednio dostosowuje jeden z dotkniętych i-węzłów.

Warto zauważyć, że fsck i podobne narzędzia, choć mogą usuwać wiele niespójności, nie dają gwarancji pełnego odzyskania wszystkich danych. W niektórych przypadkach dane mogą zostać bezpowrotnie utracone, w szczególności gdy uszkodzone zostały krytyczne struktury systemu plików.

Systemy plików, takie jak ext4 czy ZFS, implementują dodatkowe techniki, takie jak dziennikowanie (journaling) lub Copy-on-Write, aby zmniejszyć prawdopodobieństwo niespójności i przyspieszyć odzyskiwanie. Systemy plików z dziennikowaniem rejestrują zmiany, zanim zostaną one faktycznie wykonane, co umożliwia szybsze odzyskiwanie po awarii systemu.

:::quiz{src="05-10-fsck-funktionsweise-und-algorithmen.quiz.json"}:::
