---
title: Meccanismi di autenticazione
chapter: 07-sicherheitsaspekte
lesson: 07-05-authentifizierung
order: 5
machine_translated: true
---
L'autenticazione degli utenti garantisce che solo persone autorizzate ricevano l'accesso a sistemi e risorse. In questa sezione vengono presentati diversi meccanismi di autenticazione, che si basano su principi differenti: qualcosa che l'utente sa, possiede o è.

:::image{src="../media/authentifizierung-faktoren.svg" alt="Tre categorie dell'autenticazione: ciò che si sa (password, PIN), ciò che si possiede (smart card, token, smartphone), ciò che si è (biometrica)" caption="Le tre categorie di autenticazione e i metodi tipici"}:::

### Protezione a password

La protezione a password è ancora oggi uno dei metodi di autenticazione più diffusi. Gli utenti si identificano in questo caso inserendo un nome utente e una password corrispondente. Nonostante la sua semplicità e diffusione, questo approccio presenta alcune debolezze intrinseche.

Un problema principale della protezione a password risiede nella tendenza umana a scegliere password deboli o facili da indovinare. Inoltre, gli utenti tendono a riutilizzare le password su più sistemi, il che compromette ulteriormente la sicurezza. La dimenticanza degli utenti rappresenta un'altra sfida, che porta spesso a pratiche non sicure come l'annotazione delle password.

Per fronteggiare questi problemi, i sistemi moderni ricorrono spesso a criteri sulle password, che stabiliscono requisiti minimi di complessità e lunghezza delle password. Inoltre, vengono implementati meccanismi come l'autenticazione a due fattori per aumentare la sicurezza.

### Password usa e getta (One-Time-Passwords)

Le password usa e getta (OTP) rappresentano un miglioramento rispetto alle password statiche, poiché utilizzano una nuova password unica per ogni autenticazione. Un approccio classico a questo scopo è il metodo di Lamport, che si basa su una catena di hash a una via.

Nel metodo di Lamport viene dapprima scelta una password segreta «s» e viene fissato un numero $n$ di password usa e getta desiderate. Le password usa e getta vengono poi generate applicando ripetutamente una funzione di hash crittografica $f$:

- $P_n = f(f(f(f(s))))$
- $P_{n-1} = f(f(f(s)))$
- $P_{n-2} = f(f(s))$
- ...

A ogni autenticazione viene utilizzata la password successiva nella catena e poi scartata. Questo procedimento offre una sicurezza superiore rispetto alle password statiche, poiché anche in caso di intercettazione di una password non sono deducibili le password future.

Esaminiamo il procedimento con un esempio semplice: invece di una password testuale usiamo semplicemente numeri e la nostra funzione di hash è molto semplice (e sicuramente non crittograficamente sicura). Scegliamo $f(x) = (3 x^2 + 5) \mod 11$ e vogliamo generare tre password ($n=3$). Come password iniziale segreta prendiamo il numero $13$.

Calcoliamo quindi tre password usa e getta:

- $P_1 = f(13) = (3\cdot 13^2 + 5) \mod 11 = 6$
- $P_2 = f(f(13)) = f(P_1) = f(6) = 3$
- $P_3 = f(P_2) = 10$

Per l'autenticazione viene ora utilizzata la password con il numero più grande. Una volta usata con successo, viene scartata. A un attaccante non serve a nulla intercettare la password, poiché per questo dovrebbe violare la funzione di hash (crittografica). (Nel nostro esempio sarebbe banale)

:::quiz{src="07-05-authentifizierung.quiz.json"}:::