---
title: Urządzenia wyjściowe
chapter: 06-eingabeausgabe
lesson: 06-06-ausgabegeraete
order: 6
machine_translated: true
---
### Urządzenia wyjściowe

Urządzenia wyjściowe są pierwotnym interfejsem między komputerem a użytkownikiem. Rozpatrujemy tutaj zarówno metody wyjścia tekstowego, jak i graficznego.

#### Wyjście w trybie tekstowym

Tryb tekstowy jest podstawową formą wyjścia, która jest nadal używana w wielu systemach, szczególnie podczas procesu rozruchu lub w środowiskach konsolowych. Na komputerach PC x86 typowo używa się trybu VGA 3, który oferuje rozdzielczość 80x25 znaków.

Pamięć ekranu w trybie tekstowym jest zazwyczaj liniowym buforem, który w systemach x86 zaczyna się od adresu 0xB8000. Każdy znak jest reprezentowany przez dwa bajty: jeden bajt dla kodu ASCII i jeden bajt dla atrybutów, takich jak kolor pierwszego planu i tła.

#### Graficzne interfejsy użytkownika

Nowoczesne systemy operacyjne w przeważającej mierze wykorzystują graficzne interfejsy użytkownika (GUI). Opierają się one na koncepcji bufora ramki (Framebuffer), liniowego obszaru pamięci, w którym każdy piksel jest reprezentowany przez swoje wartości kolorów. Bufor ramki jest odwzorowywany w wirtualną przestrzeń adresową za pośrednictwem MMIO i może być zapisywany za pomocą normalnych operacji kopiowania.

Typowym schematem kolorów jest RGB, w którym każdy piksel jest reprezentowany przez trzy bajty (dla czerwieni, zieleni i niebieskiego). Bufor ramki jest okresowo kopiowany do pamięci graficznej karty graficznej, aby zaktualizować wyświetlanie.

Bardziej złożone systemy GUI, takie jak X-Window-System, oferują dodatkowe poziomy abstrakcji, które umożliwiają wielu aplikacjom jednoczesne rysowanie na ekranie, bez wzajemnego wpływania na siebie.

#### Karty graficzne i ich architektura

Nowoczesne karty graficzne są wysoce złożonymi systemami, które wykraczają daleko poza proste wyświetlanie pikseli. Są odpowiedzialne za:

- Renderowanie grafiki 2D i 3D
- Wykonywanie obliczeń SIMD, w szczególności dla shaderów w aplikacjach 3D lub do trenowania i wnioskowania modeli AI
- Sprzętowo przyspieszone kodowanie i dekodowanie wideo

Programowanie kart graficznych odbywa się za pośrednictwem wyspecjalizowanych API, takich jak OpenGL, Vulkan lub DirectX. Te interfejsy abstrahują złożoną architekturę sprzętową i umożliwiają programistom wydajne wykorzystanie możliwości nowoczesnych GPU. Vulkan jest przy tym tylko bardzo cienką warstwą abstrakcji i umożliwia (oraz wymusza) bardzo ziarnisty dostęp do sprzętu.

Integracja kart graficznych z systemem operacyjnym wykracza daleko poza tradycyjną koncepcję urządzeń blokowych lub znakowych. Nowoczesne akceleratory graficzne posiadają, obok pamięci wideo, również własne procesory pomocnicze, na których działają specjalnie dostosowane systemy operacyjne.

:::quiz{src="06-06-ausgabegeraete.quiz.json"}:::
