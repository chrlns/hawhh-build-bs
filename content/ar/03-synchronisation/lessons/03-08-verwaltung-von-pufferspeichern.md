---
title: إدارة المخازن المؤقتة
chapter: 03-synchronisation
lesson: 03-08-verwaltung-von-pufferspeichern
order: 8
machine_translated: true
---
### إدارة المخازن المؤقتة

تعد السامافور مناسبة بشكل ممتاز لإدارة المخازن المؤقتة (Pufferspeicher)، لا سيما في مشكلة المنتج المستهلك (Erzeuger-Verbraucher). ويُستخدم هنا عادة ثلاثة سامافور:

- Mutex S لمزامنة الوصول إلى المخزن المؤقت
- سامافور عام B لعدّ أماكن المخزن المؤقت المشغولة
- سامافور عام F لعدّ أماكن المخزن المؤقت الحرة

ويتيح هذه التركيبة إدارة كفوءة وآمنة للمخزن المؤقت، من خلال تنسيق المنتج والمستهلك وتجنب أخطاء الفيض (Overflow) أو النقص (Underflow).

**مشكلة المنتج المستهلك**

مشكلة المنتج المستهلك هي مثال كلاسيكي لتطبيق السامافور. وهي تصف وضعاً يضع فيه عملية أو أكثر من عمليات المنتج بيانات في مخزن مؤقت مشترك، بينما تزيل عملية أو أكثر من عمليات المستهلك هذه البيانات من المخزن المؤقت. التحدّي يكمن في مزامنة الوصول إلى المخزن المؤقت وضمان عدم حدوث فيض (أي عدد كبير جداً من العناصر بالنسبة للمخزن المؤقت) ولا نقص.

يبدو الحل بالسامافور عادة كما يلي:

```
// Initialisierung
mutex = 1; // Mutex für den Pufferzugriff
full = 0;  // Zähler für belegte Plätze
empty = n; // Zähler für freie Plätze, n = Puffergröße

// Erzeuger-Prozess
while (true) {
    item = produce_item();
    P(empty);
    P(mutex);
    insert_item(item);
    V(mutex);
    V(full);
}

// Verbraucher-Prozess
while (true) {
    P(full);
    P(mutex);
    item = remove_item();
    V(mutex);
    V(empty);
    consume_item(item);
}
```

يضمن هذا التنفيذ وصول المنتج والمستهلك إلى المخزن المؤقت بشكل منسّق، دون حدوث صراعات أو فقدان بيانات.

:::quiz{src="03-08-verwaltung-von-pufferspeichern.quiz.json"}:::
