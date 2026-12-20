---
title: Kontrola dostępu i zarządzanie zasobami
chapter: 07-sicherheitsaspekte
lesson: 07-03-zugriffskontrolle
order: 3
machine_translated: true
---
Skuteczna kontrola dostępu do zasobów i ich zarządzanie są fundamentalnymi aspektami bezpieczeństwa systemów operacyjnych. W tej sekcji omawiane są trzy centralne koncepcje: domeny ochrony, listy kontroli dostępu i możliwości (capabilities). Mechanizmy te stanowią podstawę implementacji polityk bezpieczeństwa w nowoczesnych systemach operacyjnych.

### Domeny ochrony

Domeny ochrony stanowią koncepcję strukturyzacji i kontroli praw dostępu w systemach operacyjnych. Domenę można zdefiniować jako zbiór par (obiekt, uprawnienie), przy czym każda para określa konkretny obiekt oraz podzbiór operacji, które mogą być wykonane na tym obiekcie.

W praktyce często dla każdego użytkownika konfiguruję się własną domenę ochrony, która określa, jakie akcje może wykonywać dany użytkownik. Istotną cechą domen ochrony jest to, że proces zawsze jest wykonywany w ramach określonej domeny ochrony. Umożliwia to granularną kontrolę praw dostępu na poziomie systemu.

Ilustracyjny przykład implementacji domen ochrony można znaleźć w systemach opartych na UNIX (w tym Linux). Tutaj domena jest definiowana przez kombinację identyfikatora użytkownika (UID) i identyfikatora grupy (GID). Podczas logowania przypisuje się te identyfikatory użytkownikowi lub powłoce użytkownika. Procesy dziedziczą te wartości, które są następnie wykorzystywane do sprawdzania praw dostępu.

Stosowanie domen ochrony pozwala systemom operacyjnym na wdrożenie zasady najmniejszych uprawnień (Principle of Least Privilege). Zasada ta mówi, że każdy proces powinien być wyposażony tylko w minimalnie niezbędne uprawnienia, aby wykonać swoje zadania. Dzięki temu potencjalny zakres szkód w przypadku przejęcia jest znacznie ograniczony.

### Listy kontroli dostępu (Access Control Lists)

Listy kontroli dostępu (ACLs) stanowią elastyczny mechanizm implementacji granularnych kontroli dostępu. W tym podejściu dla każdego chronionego obiektu prowadzi się listę, która określa, jakie podmioty (procesy uzyskujące dostęp lub użytkownicy) mają jakie uprawnienia do obiektu.

Istotną zaletą ACL jest ich elastyczność. Umożliwiają one definiowanie bardzo konkretnych praw dostępu, które mogą wykraczać poza klasyczne prawa odczytu, zapisu i wykonania (RWX). Pozwala to na precyzyjne dostosowanie praw dostępu do wymagań złożonych systemów i aplikacji.

Ponadto ACL wspierają koncepcję kontroli dostępu opartej na rolach (Role-Based Access Control, RBAC). W tym przypadku uprawnienia dostępu mogą być przypisywane nie tylko poszczególnym użytkownikom, ale również grupom lub rolom. Znacznie to upraszcza zarządzanie prawami dostępu w dużych organizacjach, ponieważ użytkownikom można po prostu przypisywać role, zamiast musieć definiować indywidualne uprawnienia dla każdego użytkownika i każdego obiektu.

*[w przygotowaniu]*

Pomimo swojej elastyczności ACL mają również wady. Zarządzanie ACL może stać się złożone przy dużej liczbie obiektów i użytkowników. Ponadto sprawdzanie praw dostępu przy rozbudowanych ACL może prowadzić do spadków wydajności, ponieważ przy każdym dostępie trzeba przeszukać odpowiednią listę.
