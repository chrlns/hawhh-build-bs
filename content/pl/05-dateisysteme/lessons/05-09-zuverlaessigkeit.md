---
title: Niezawodność systemów plików
chapter: 05-dateisysteme
lesson: 05-09-zuverlaessigkeit
order: 9
machine_translated: true
---
Niezawodność systemów plików jest ważnym aspektem, ponieważ utrata lub korupcja danych mogą mieć poważne konsekwencje dla użytkowników i aplikacji. W szczególności nieoczekiwane awarie systemu lub zaniki zasilania mogą prowadzić do niespójności w systemie plików, gdy dane w pamięci podręcznej nie zostały jeszcze zapisane na nośnik danych. Aby sprostać tym wyzwaniom, opracowano różne mechanizmy sprawdzania spójności i odzyskiwania.

### Sprawdzanie spójności i odzyskiwanie

Podstawową ideą sprawdzania spójności jest porównanie aktualnego stanu systemu plików z oczekiwanym stanem spójnym i w razie odchyleń interwencja korygująca. Odbywa się to typowo za pomocą specjalnych narzędzi dostosowanych do konkretnej struktury systemu plików. Przykładami są `scandisk` dla systemów plików FAT, `chkdsk` dla NTFS i `fsck` dla systemów opartych na Uniksie.

Narzędzia te wykonują szereg testów, aby wykrywać i usuwać różne rodzaje niespójności. Do najczęstszych problemów należą:

- Zgubione bloki, które nie są oznaczone ani jako zajęte, ani jako wolne
- Bloki zajęte podwójnie, błędnie przypisane kilku plikom
- Niespójności w strukturach katalogów
- Błędne atrybuty plików lub metadane

Niektóre narzędzia sprawdzają również bloki danych, tworząc sumy kontrolne i porównując je z sumami kontrolnymi zapisanymi w metadanych. Ma to jak najbardziej sens, ponieważ talerze w mechanicznych dyskach twardych z czasem rozwijają defekty powierzchni. Defekty te powodują, że poszczególne bloki dysku nie mogą już zostać odczytane. Ponieważ dane użytkowe (czyli bloki danych) stanowią znacznie większą część wszystkich danych niż metadane systemu plików, bardziej prawdopodobne jest, że te błędy wystąpią najpierw w danych użytkowych, które przy opisanym powyżej sprawdzaniu spójności nie zostałyby wykryte.

Również dyski półprzewodnikowe (SSD) starzeją się z czasem, przez co bloki danych stają się coraz trudniejsze do odczytu. Dlatego aktualne systemy plików, takie jak ZFS czy btrfs, co do zasady zapisują sumy kontrolne dla wszystkich bloków danych, dzięki czemu błędy te są przynajmniej wykrywane (choć jeszcze nie usuwane).

:::quiz{src="05-09-zuverlaessigkeit.quiz.json"}:::
