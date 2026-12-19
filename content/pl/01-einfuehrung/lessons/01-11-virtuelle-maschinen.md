---
title: Maszyny wirtualne
chapter: 01-einfuehrung
lesson: 01-11-virtuelle-maschinen
order: 11
machine_translated: true
---
### Maszyny wirtualne

Maszyny wirtualne oferują poziom abstrakcji nad sprzętem fizycznym i umożliwiają jednoczesne wykonywanie kilku systemów operacyjnych na jednym hoście fizycznym. Hiperwizor (lub monitor maszyny wirtualnej) zarządza przydziałem zasobów między różnymi maszynami wirtualnymi.

To podejście oferuje znaczne zalety pod względem izolacji i wykorzystania zasobów. Różne systemy operacyjne mogą działać obok siebie na tym samym sprzęcie, nie wpływając na siebie nawzajem. Jest to szczególnie przydatne w środowiskach serwerowych, gdzie umożliwia efektywną konsolidację zasobów.

Wyzwaniami przy maszynach wirtualnych są narzut spowodowany dodatkową warstwą abstrakcji oraz złożone zarządzanie zasobami i planowanie przez hiperwizor. Tematem wirtualizacji zajmiemy się w [Rozdziale 8: Wirtualizacja](../../pages/08-virtualisierung/08-01-vorteile.html).

### Podejścia hybrydowe

W praktyce wiele nowoczesnych systemów operacyjnych wykorzystuje podejścia hybrydowe, które łączą właściwości różnych struktur. Jądro Linuksa na przykład, chociaż pierwotnie zaprojektowane jako monolityczne, dzięki wprowadzeniu ładowalnych modułów jądra przejęło pewne właściwości systemu modularnego.

Windows NT i macOS (Darwin) są kolejnymi przykładami jąder hybrydowych, które starają się wykorzystać zalety różnych podejść. Łączą małe jądro z dodatkowymi usługami, które częściowo działają w trybie jądra, a częściowo w trybie użytkownika.

Te podejścia hybrydowe dążą do kompromisu między wydajnością, elastycznością i łatwością konserwacji. Pozwalają wykorzystać zalety różnych struktur i jednocześnie zminimalizować ich odpowiednie wady.

Wybór struktury systemu operacyjnego zależy od różnych czynników, w tym od platformy docelowej, wymagań wydajnościowych i pożądanej elastyczności. Każde podejście ma swoje specyficzne mocne i słabe strony.

System operacyjny dla ściśle zdefiniowanego systemu komputerowego, np. projektu wbudowanego, być może z ograniczonymi zasobami, będzie prawdopodobnie sensowniej eksploatowany z ściśle zdefiniowanym jądrem monolitycznym niż z elastycznym, ale bardziej złożonym mikrojądrem.

:::quiz{src="01-11-virtuelle-maschinen.quiz.json"}:::
