---
title: الحواجز
chapter: 03-synchronisation
lesson: 03-09-barrieren
order: 9
machine_translated: true
---
الحواجز (Barrieren) هي آليات مزامنة طُوّرت خصيصاً لتنسيق عدة خيوط أو عمليات تعمل بالتوازي. والمفهوم الأساسي للحاجز هو أن عدداً محدداً من الخيوط يتوقف في نقطة معينة من تنفيذه وينتظر حتى تبلغ جميع الخيوط المشاركة هذه النقطة. ولا يُسمح حينها فقط لجميع الخيوط باستئناف التنفيذ في الوقت نفسه.

التطبيق الرئيسي للحواجز يوجد في السيناريوهات التي تعالج فيها عدة خيوط مهمة على مراحل، حيث يجب استكمال كل مرحلة قبل أن يمكن بدء المرحلة التالية. ومثال نموذجي لذلك هو المحاكاة العددية المتوازية، حيث يجب على جميع الخيوط إنهاء حساباتها في كل خطوة زمنية قبل أن يمكن بدء الخطوة الزمنية التالية.

وفي الممارسة، تُستخدم الحواجز غالباً في الحسابات العلمية وخوارزميات الفرز المتوازية والأنظمة الموزعة. وهي مفيدة بشكل خاص في الظروف التي يلزم فيها استئناف جميع الخيوط في الوقت نفسه بعد نقطة مزامنة.

**التنفيذ باستخدام Mutex/سامافور**

تنفيذ حاجز باستخدام Mutex (Mutual Exclusion) ومتغيرات الشرط (Bedingungsvariablen) هو نهج كلاسيكي في المعالجة المتوازية. إليك تنفيذ ممكن بلغة Java:

### حاجز قابل لإعادة الاستخدام بواسطة السامافور

```java
import java.util.concurrent.Semaphore;
	
public class Barrier {
	
	private final int p;    // Gesamtanzahl der Threads
	private int count = 0;  // Threads in der aktuellen Phase
	private final Semaphore mutex = new Semaphore(1);
	private final Semaphore gate = new Semaphore(0);
	
	public Barrier(int p) {
		this.p = p;
	}
	
	public void barrier() throws InterruptedException {
		mutex.acquire();
		count++;
		if (count == p) {
			gate.release(p);
		}
		mutex.release();
		
		gate.acquire(); // Alle Threads warten hier
		
		mutex.acquire();
		count--;
		mutex.release();
	}
}
```

وفي الممارسة، لا يستخدم المرء هذا التنفيذ بلغة Java، بل يستخدم الصنف `CyclicBarrier` من مكتبة Java القياسية.

وفي هذا التنفيذ يُستخدم سامافور ثنائي «mutex» لحماية الجزء الحرج الذي تُحدَّث فيه متغير العدّ `count`.

:::quiz{src="03-09-barrieren.quiz.json"}:::
