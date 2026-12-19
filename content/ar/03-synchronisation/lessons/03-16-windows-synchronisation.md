---
title: آليات المزامنة في Windows
chapter: 03-synchronisation
lesson: 03-16-windows-synchronisation
order: 16
machine_translated: true
---
### دوال الانتظار

يوفر Windows مفهوماً معماً لمزامنة الخيوط والعمليات عبر ما يسمى بدوال الانتظار (Wait-Funktionen). وهذه الدوال تمثل آلية موحّدة للانتظار على كائنات مزامنة مختلفة. الفكرة الأساسية وراء دوال الانتظار هي تعليق خيط حتى يحدث حدث معين أو يتم بلوغ مهلة زمنية (Timeout).

أهم خصائص دوال الانتظار في Windows هي:

- هي تفحص ما إذا كانت الشروط المحددة قائمة.
- إذا لم تتحقق الشروط، يُعلَّق الخيط المستدعي.
- لا تعود إلا عندما يكون كائن المزامنة المحدد (أو جميع الكائنات المحددة) في حالة «signalisiert» أو تحدث مهلة زمنية.
- بعد العودة، يتغير عادة حالة كائن المزامنة (بشكل نموذجي يعود إلى «nicht-signalisiert»).

أهم دوال الانتظار في Windows هي:

- `WaitForSingleObject`: تنتظر على كائن مزامنة واحد.
- `WaitForMultipleObjects`: تتيح الانتظار على عدة كائنات مزامنة في الوقت نفسه.
- `SignalObjectAndWait`: تجمع بين الإشارة إلى كائن والانتظار على كائن آخر في عملية ذرية.

يمكن استخدام هذه الدوال مع كائنات مزامنة مختلفة مثل Mutexe والسامافور والEvents والخيوط. ويعتمد التنفيذ الدقيق لوظيفة الانتظار على كائن المزامنة المعني، مما يشبه مفهوم الواجهات في لغات البرمجة كائنية التوجه.

### أمثلة على دوال الانتظار

لتوضيح استخدام دوال الانتظار في Windows، لننظر في بعض الأمثلة المحددة:

**السامافور**

في السامافور، تناظر دالة `WaitForSingleObject` العملية الكلاسيكية P (أو `wait`):

```c
DWORD WaitForSingleObject(HANDLE hSemaphore, DWORD dwMilliseconds);
```

تُنقص هذه الدالة عدّاد السامافور. وإذا كان العدّاد الصفر بالفعل، يُعلَّق الخيط المستدعي حتى تتم الإشارة إلى السامافور أو تنتهي المهلة الزمنية المحددة.

تنفَّذ العملية V المقابلة (أو `signal`) عبر الدالة `ReleaseSemaphore`:

```c
BOOL ReleaseSemaphore(HANDLE hSemaphore, LONG lReleaseCount, LPLONG lpPreviousCount);
```

تزيد هذه الدالة عدّاد السامافور وتُشير إلى الخيوط المنتظرة.

**الخيوط**

مع كائنات الخيوط، يُستخدم `WaitForSingleObject` للانتظار على إنهاء خيط، مشابه للدالة `join` في الأنظمة الأخرى:

```c
DWORD WaitForSingleObject(HANDLE hThread, DWORD dwMilliseconds);
```

تعلّق هذه الدالة الخيط المستدعي حتى ينتهي الخيط المحدد أو تنتهي المهلة الزمنية.

**Mutexe**

لـ Mutexe، يُستخدم `WaitForSingleObject` لاكتساب Mutex:

```c
DWORD WaitForSingleObject(HANDLE hMutex, DWORD dwMilliseconds);
```

إذا كان Mutex مشغولاً بالفعل، يُعلَّق الخيط المستدعي. ويتم تحرير Mutex عبر الدالة `ReleaseMutex`:

```c
BOOL ReleaseMutex(HANDLE hMutex);
```

**Events**

يمكن إعادة ضبط Events في Windows يدوياً أو تلقائياً. ويُستخدم `WaitForSingleObject` للانتظار على الإشارة إلى Event:

```c
DWORD WaitForSingleObject(HANDLE hEvent, DWORD dwMilliseconds);
```

تتم الإشارة إلى Event عبر الدالة `SetEvent`:

```c
BOOL SetEvent(HANDLE hEvent);
```

:::quiz{src="03-16-windows-synchronisation.quiz.json"}:::
