---
title: Mikrojądra
chapter: 01-einfuehrung
lesson: 01-10-mikrokerne
order: 10
machine_translated: true
---
### Mikrojądra

W odpowiedzi na wady systemów monolitycznych rozwinęło się podejście mikrojądra. W tej strukturze jądro zawiera tylko minimalnie niezbędne funkcje, podczas gdy większość usług systemu operacyjnego jest przenoszona do trybu użytkownika.

Mikrojądro jest typowo odpowiedzialne za podstawowe zadania, takie jak zarządzanie procesami, prosta komunikacja międzyprocesowa i podstawowe zarządzanie pamięcią. Inne usługi, takie jak systemy plików, sterowniki urządzeń i protokoły sieciowe, działają jako osobne procesy w trybie użytkownika (lub w trybie o ograniczonych prawach, np. Ring 1/2 w architekturze x86).

Ta struktura modularna oferuje kilka zalet. Poprawia stabilność systemu, ponieważ błąd w jednej usłudze nie musi koniecznie wpływać na cały system. Na przykład zawieszona usługa może zostać po prostu ponownie uruchomiona przez jądro. Usługi działają rozdzielnie, dostęp jednej usługi do innej jest możliwy tylko przez zdefiniowane interfejsy. Ponadto struktura modularna ułatwia rozbudowę i konserwację systemu, ponieważ komponenty można łatwiej wymieniać lub aktualizować.

Ceną za tę elastyczność jest jednak w porównaniu z jądrem monolitycznym często niższa wydajność z powodu narzutu spowodowanego częstymi przełączeniami kontekstu (czyli przełączaniem między działającymi programami) i komunikacją międzyprocesową (komunikacją między działającymi programami). Przełączanie między różnymi poziomami uprawnień, np. między Ring 0 a Ring 3, było w starych architekturach procesorów niekorzystne pod względem wydajności, ponieważ w wielu przypadkach przy tych przełączeniach trzeba było unieważniać pamięci cache, aby przypadkowo dane z jednego poziomu uprawnień nie były widoczne w innym. Obecnie oznaczanie (tagowanie) linii cache zazwyczaj nie jest już konieczne (ARM 2009).

Znanymi przykładami systemów mikrojądrowych są MINIX[^fn1] lub GNU Hurd[^fn2].

### Model klient-serwer

Model klient-serwer rozszerza koncepcję mikrojądra i nadaje się szczególnie do systemów rozproszonych i dużych komputerów klastrowych. W tej strukturze system opiera się na mikrojądrze, ale usługi mogą być udostępniane przez sieć.

Ta architektura umożliwia wysoką skalowalność i elastyczność, ponieważ usługi można dynamicznie dodawać lub usuwać i mogą być nawet rozproszone na kilku maszynach fizycznych. Szczególnie dobrze nadaje się do aplikacji w środowiskach rozproszonych i scenariuszach cloud computing.

Wyzwaniami tego modelu są złożoność komunikacji i synchronizacji między komponentami rozproszonymi oraz z pewnością wyższe opóźnienia (latencje) w komunikacji sieciowej.


[^fn1]: https://www.minix3.org/
[^fn2]: https://www.gnu.org/software/hurd/

:::quiz{src="01-10-mikrokerne.quiz.json"}:::
