---
title: Możliwości (Capabilities)
chapter: 07-sicherheitsaspekte
lesson: 07-04-capabilities
order: 4
machine_translated: true
---
### Możliwości (Capabilities)

Możliwości (capabilities) stanowią alternatywne podejście do kontroli dostępu, które różni się od ACL. W tej koncepcji prawa dostępu są zapisywane nie dla obiektu, lecz dla podmiotu (procesu lub użytkownika). Każdy proces dysponuje listą możliwości (capabilities), która definiuje jego dozwolone operacje na określonych obiektach.

Istotną zaletą możliwości (capabilities) jest ich wydajność przy wykonaniu. Ponieważ proces nosi swoje prawa dostępu bezpośrednio przy sobie, nie jest wymagane czasochłonne przeszukiwanie ACL. Może to prowadzić do znacznej poprawy wydajności, zwłaszcza w systemach z częstymi sprawdzaniami dostępu.

Ponadto możliwości (capabilities) bardzo dobrze wspierają zasadę hermetyzacji procesów. Proces może uzyskać dostęp tylko do tych obiektów, dla których posiada explicite możliwości (capabilities). Ułatwia to wdrożenie zasady najmniejszych uprawnień i może zwiększyć bezpieczeństwo całego systemu.

Jednak podejście oparte na możliwościach (capabilities) niesie również ze sobą wyzwania. Istotną wadą jest trudność cofnięcia lub modyfikacji praw dostępu do określonego obiektu. Ponieważ uprawnienia są zapisane rozproszenie u procesów, taka zmiana wymaga potencjalnie przeszukania i zaktualizowania wszystkich procesów w systemie.

Pomimo tych wyzwań możliwości (capabilities) znajdują zastosowanie w różnych nowoczesnych systemach operacyjnych i architekturach bezpieczeństwa, często w połączeniu z innymi mechanizmami kontroli dostępu. Oferują one szczególnie w systemach rozproszonych i architekturach mikojądrowych interesujące możliwości implementacji granularnej kontroli dostępu.

Wybór między ACL a możliwościami (capabilities) — lub kombinacją obu podejść — zależy od specyficznych wymagań i charakterystyk danego systemu. Nowoczesne systemy operacyjne mają tendencję do implementowania elastycznych frameworków, które wspierają różne mechanizmy kontroli dostępu, umożliwiając w ten sposób optymalne dostosowanie do różnych wymagań bezpieczeństwa.

:::quiz{src="07-04-capabilities.quiz.json"}:::
