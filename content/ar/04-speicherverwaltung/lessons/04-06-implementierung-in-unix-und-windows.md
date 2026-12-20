---
title: التنفيذ في Unix وWindows
chapter: 04-speicherverwaltung
lesson: 04-06-implementierung-in-unix-und-windows
order: 6
machine_translated: true
---
### التنفيذ في Unix وWindows

يختلف تنفيذ الذاكرة الافتراضية بين أنظمة التشغيل المختلفة؛ وفيما يلي أمثلة على الفروق بين Unix وWindows، اللذين يتّبعان نهجين مختلفين.

في الأنظمة المستندة إلى Unix:

- استخدام استراتيجية إحلال عالمية
- استخدام «Page Daemon»، الذي يفحص حالة الذاكرة دورياً ويرحّل الصفحات عند الحاجة
- استخدام خوارزمية ساعة (Clock-Algorithmus) معدّلة لإحلال الصفحات
- تنفيذ عملية «Swapper» التي تُدخل العمليات كاملة وتُخرجها لتنظيم ضغط الذاكرة

في Windows:

- استخدام استراتيجية إحلال محلية تستند إلى نموذج *مجموعة العمل* (Working Set)
- تملك كل عملية مجموعة عمل (Working Set) دنيا وعليا
- استخدام «Balance Set Manager»، الذي يفحص حالة النظام دورياً
- تنفيذ «Working Set Manager» الذي يضبط حجم مجاميع العمل (Working Sets) للعمليات
- دمج استراتيجيات مجموعة العمل وتكرار أخطاء الصفحة (Page Fault Frequency) لتخصيص ذاكرة تكيّفي

:::quiz{src="04-06-implementierung-in-unix-und-windows.quiz.json"}:::
