---
title: Priorytety i grupy w CFS
chapter: 02-prozesse
lesson: 02-13-prioritaeten-und-gruppen-im-cfs
order: 13
machine_translated: true
---
### Priorytety i grupy w CFS

CFS uwzględnia również priorytety i implementuje koncepcję grupowania, aby zapewnić sprawiedliwy podział zasobów.

Priorytety w CFS są realizowane poprzez wagowanie wirtualnego czasu wykonania. Wzór na aktualizację wirtualnego czasu wykonania (`vruntime`) brzmi:

$$ \texttt{vruntime } += t \cdot ( \text{ Gewichtung basierend auf nice-Wert}) $$

Przy tym niski poziom nice (wyższy priorytet) prowadzi do wolniejszego wzrostu vruntime, podczas gdy wysoki poziom nice (niższy priorytet) prowadzi do szybszego wzrostu. Powoduje to, że taski o niskim priorytecie szybciej wędrują w prawo w drzewie czerwono-czarnym i są tym samym rzadziej wybierane.

Koncepcja grup tasków umożliwia CFS zapewnienie sprawiedliwości nie tylko między poszczególnymi taskami, ale także między grupami tasków. Każda grupa otrzymuje wspólną wartość vruntime, która jest używana do decyzji planowania między grupami. Wewnątrz grupy stosuje się następnie ponownie algorytm CFS, aby sprawiedliwie podzielić czas obliczeniowy między członków grupy.

Godną uwagi właściwością CFS jest jego przyjazność wobec procesów obciążonych we/wy. Ponieważ takie procesy często się blokują i zużywają mniej czasu CPU, pozostają one tendencjonalnie po lewej stronie w drzewie czerwono-czarnym i są faworyzowane przy wyborze, gdy są gotowe do obliczeń. Prowadzi to do dobrej responsywności systemu przy obciążeniach intensywnych pod względem we/wy.

:::quiz{src="02-13-prioritaeten-und-gruppen-im-cfs.quiz.json"}:::
