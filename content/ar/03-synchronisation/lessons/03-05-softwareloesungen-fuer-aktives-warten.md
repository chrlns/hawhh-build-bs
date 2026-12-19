---
title: حلول برمجية للانتظار النشط
chapter: 03-synchronisation
lesson: 03-05-softwareloesungen-fuer-aktives-warten
order: 5
machine_translated: true
---
### حلول برمجية للانتظار النشط

توجد حلول برمجية مختلفة لتنفيذ الانتظار النشط، تحاول استيفاء المتطلبات الأساسية للإقصاء المتبادل. ومن الحلول المعروفة خوارزمية Peterson، التي قدّمها Gary L. Peterson عام 1981. ويضمن هذا الخوارزم الإقصاء المتبادل لعمليتين دون الحاجة إلى دعم العتاد.

يستخدم خوارزمية Peterson متغيرين مشتركين:

- `turn`: متغير يحدد أي عملية هي التالية المسموح لها بدخول الجزء الحرج.
- `interested`: مصفوفة من القيم المنطقية (Booleans) تشير إلى ما إذا كانت عملية مهتمة بدخول الجزء الحرج. لعمليتين P0 وP1 يمثّل `interested[0]` العملية P0 و`interested[1]` العملية P1. ويُسمى المتغير أحياناً أيضاً `flag`.

إليك الشيفرة شبهية (Pseudocode) لخوارزمية Peterson لعمليتين:

```
// Variablen für einen kritischen Abschnitt
int turn;  // Initialisiert mit 0 oder 1
boolean interested[2];  // Beide auf false initialisiert

// Prozedur für Prozess Pi (i = 0 oder 1)
void enter_critical_section(int i) {
	int other = 1 - i;     // Index des anderen Prozesses
	interested[i] = true;  // Zeige Interesse am Betreten des kritischen Abschnitts
	turn = other;  // Setze turn auf den anderen Prozess
	while (turn != i && interested[other]) {  // Aktives Warten
		// Warte, bis entweder turn auf i gesetzt wird oder 
		// der andere Prozess nicht mehr interessiert ist
	}
}

void leave_critical_section(int i) {
	interested[i] = false;  // Zeige kein Interesse mehr
}
```

للتوضيح باختصار (`interested` يُسمى أحياناً أيضاً `flag`): تعلن العملية Pi أولاً عن اهتمامها (`interested[i] = true`)، ثم تمنح الأسبقية للعملية الأخرى (`turn = 1 - i`). ما دام `turn != i` **و** العملية الأخرى مهتمة، تظل Pi في الحلقة (انتظار نشط). بمجرد زوال أحد الشرطين، تدخل Pi الجزء الحرج؛ وعند المغادرة تعيد ضبط `interested[i]` إلى `false`.

مثال مع P0 وP1:

1. تستدعي P0 الدالة `enter_critical_section(0)`: فيكون `interested[0] = true` و`turn = 1`.
2. تستدعي P1 الدالة `enter_critical_section(1)`: فيكون `interested[1] = true` و`turn = 0`.
3. تتحقق P0: يصبح `turn` الآن 0 (وقد ضغطت P1 قيمة turn على P0)، إذن شرط الحلقة `turn != 0` غير محقق — فتغادر P0 الحلقة وتدخل الجزء الحرج. وتتحقق P1: كل من `turn != 1` و`interested[0]` صحيحان، فتنتظر P1 انتظاراً نشطاً.
4. تغادر P0 القسم: `interested[0] = false`. وبهذا يكون شرط انتظار P1 قد تحقق أيضاً — فتدخل P1 الجزء الحرج.

وبسبب الفحص النشط المتكرر للشروط، فإن الخوارزمية غير كفوءة في استهلاك الموارد؛ إلا أنها قد تكون مفيدة على الأنظمة التي تفتقر إلى دعم العتاد للمزامنة.

:::quiz{src="03-05-softwareloesungen-fuer-aktives-warten.quiz.json"}:::
