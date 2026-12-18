---
title: Procedura challenge-response
chapter: 07-sicherheitsaspekte
lesson: 07-06-challenge-response-verfahren
order: 6
machine_translated: true
---
### Procedura challenge-response

Nei procedimenti challenge-response il server invia una sfida (challenge) al client, che deve rispondervi con una risposta corrispondente (response).

Un esempio semplice di un tale procedimento potrebbe essere il seguente:

1. Il client sceglie un algoritmo segreto, ad es. $f(x) = x^2$.
2. Al momento del login il server sceglie un numero casuale, ad es. $x = 7$, e calcola $f(7) = 7^2 = 49$.
3. Il server invia la challenge $y_1 = 7$ al client.
4. Il client, che conosce l'algoritmo, calcola anch'esso $f(7) = 7^2 = 49$.
5. Il client invia la response $y_2 = 49$ al server.
6. Il server confronta la response $y_2$ con il valore atteso $f(7) = 49$ precalcolato nel passaggio 2 e, in caso di corrispondenza, concede l'accesso.

In pratica vengono naturalmente utilizzate funzioni più complesse, spesso funzioni di hash crittografiche, che possono variare a seconda dell'orario del giorno o di altri fattori. Questo procedimento offre il vantaggio che il segreto vero e proprio (l'algoritmo) non viene mai trasmesso sulla rete.

### Autenticazione per possesso

Nell'autenticazione per possesso l'accesso viene concesso se l'utente è in possesso fisico di un determinato dispositivo o token. Un esempio tipico sono le smart card.

Le smart card contengono un microchip integrato in grado di eseguire operazioni crittografiche. Durante l'autenticazione il sistema comunica con la smart card, in modo simile alla procedura challenge-response. Il vantaggio è che la chiave privata non lascia mai la smart card, il che aumenta la sicurezza.

Tra le implementazioni di questo concetto rientrano anche le chiavi di sicurezza hardware o l'uso di smartphone come dispositivi di autenticazione.

### Autenticazione biometrica

L'autenticazione biometrica utilizza caratteristiche fisiche o comportamentali uniche per l'identificazione degli utenti. Tra le caratteristiche biometriche più comuni rientrano:

- Impronte digitali
- Riconoscimento facciale
- Irrisi (pattern dell'iride)
- Profili vocali
- Geometria della mano
- Analisi del passo

I metodi biometrici offrono il vantaggio di non poter essere dimenticati o perduti come password o token. Tuttavia, comportano anche sfide proprie, come la necessità di hardware specifico per la rilevazione delle caratteristiche e preoccupazioni etiche riguardo alla memorizzazione e al trattamento dei dati biometrici.

Un altro aspetto importante è l'immutabilità delle caratteristiche biometriche: mentre una password compromessa può semplicemente essere cambiata, questo non è possibile per un'impronta digitale. Pertanto, i sistemi biometrici devono essere protetti contro contraffazioni e attacchi replay con particolare cura.

:::quiz{src="07-06-challenge-response-verfahren.quiz.json"}:::