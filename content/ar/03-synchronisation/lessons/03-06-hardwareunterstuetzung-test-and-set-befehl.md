---
title: دعم العتاد: أمر Test-and-Set
chapter: 03-synchronisation
lesson: 03-06-hardwareunterstuetzung-test-and-set-befehl
order: 6
machine_translated: true
---
### دعم العتاد: أمر Test-and-Set

ولتحسين كفاءة الانتظار النشط وتمكين العمليات الذرية، توفر المعالجات الحديثة أوامر عتاد خاصة مثل أمر «Test-and-Set». ويتيح هذا الأمر التحقق من متغير وضبطه في خطوة واحدة غير قابلة للانقطاع.

يمكن تمثيل أمر «Test-and-Set» في الشيفرة شبهية (Pseudocode) كما يلي (أي أن العتاد ينفّذه تقريباً هكذا):

```
boolean TestAndSet(int* i) {
    if (*i == 0) {
        *i = 1;
        return true;
    } else {
        return false;
    }
}
```

وبمساعدة هذا الأمر يمكن تنفيذ آلية قفل بسيطة:

```
while (TestAndSet(&lock) == FALSE) {}; 
// Kritischer Abschnitt
lock = 0; // Freigabe
```

يضمن هذا التنفيذ أنه لا يمكن سوى عملية واحدة في كل مرة دخول الجزء الحرج.

:::quiz{src="03-06-hardwareunterstuetzung-test-and-set-befehl.quiz.json"}:::
