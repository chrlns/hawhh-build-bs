---
title: Techniki dostępu
chapter: 06-eingabeausgabe
lesson: 06-03-zugriffstechniken
order: 3
machine_translated: true
---
### Techniki dostępu

Aby uzyskać dostęp do urządzeń I/O i ich kontrolerów, istnieją różne techniki, które różnią się wydajnością i złożonością. Trzy główne metody to dostęp portowy, Memory-Mapped I/O i bezpośredni dostęp do pamięci (DMA).

#### Dostęp portowy

W dostępie portowym, znanym również jako Programmed I/O, CPU używa specjalnych poleceń, aby uzyskać dostęp do rejestrów kontrolera. Ta metoda wykorzystuje osobną przestrzeń adresową I/O, która różni się od przestrzeni adresowej pamięci głównej. Typowe polecenia to `in` do odczytu i `out` do zapisu danych.

Przykład w asemblerze x86 może wyglądać następująco:

```
mov ecx, 4
loop: jz end
  in eax, 0x10  # Lese 32 Bit von Port 16 (0x10)
  mov [ebx], eax
  add ebx, 1
  sub ecx, 1
  jmp loop
end:
```

Ten kod odczytuje 12 bajtów (4 x 32 bity) z portu I/O. Dostęp portowy jest stosunkowo prosty w implementacji, ale wymaga dużej pracy CPU.

#### Memory-Mapped I/O

W Memory-Mapped I/O rejestry i pamięć kontrolera są odwzorowywane w przestrzeń adresową pamięci wirtualnej. Umożliwia to dostęp do urządzeń I/O za pomocą tych samych poleceń, które są używane do normalnych dostępu do pamięci. Zaleta polega na jednolitym traktowaniu operacji pamięciowych i I/O, co upraszcza programowanie i potencjalnie poprawia wydajność.

Szczególnie w przypadku urządzeń, które same posiadają własne obszary pamięci, na przykład kart graficznych z ich pamięcią wideo, jest sterowanych za pomocą MMIO.

#### Bezpośredni dostęp do pamięci (DMA)

DMA jest zaawansowaną techniką, która umożliwia przesyłanie dużych ilości danych bezpośrednio między urządzeniami I/O a pamięcią główną, bez obciążania CPU przy każdym transferze danych. W tej metodzie system operacyjny przekazuje kontrolerowi DMA początkowy adres i rozmiar odpowiedniego obszaru pamięci głównej. Kontroler DMA samodzielnie steruje następnie transferem danych między kontrolerem urządzenia a pamięcią główną.

Po zakończeniu operacji kontroler DMA informuje system operacyjny za pomocą przerwania o końcu transferu. DMA jest szczególnie wydajne przy przesyłaniu dużych ilości danych, ponieważ odciąża CPU i umożliwia przetwarzanie równoległe.

Wybór odpowiedniej techniki dostępu zależy od różnych czynników, takich jak rodzaj urządzenia, wymagana prędkość transmisji i architektura systemu. Nowoczesne systemy operacyjne często implementują kombinację tych technik, aby zoptymalizować wydajność operacji I/O i jak najlepiej wykorzystać zasoby systemu.

:::quiz{src="06-03-zugriffstechniken.quiz.json"}:::
