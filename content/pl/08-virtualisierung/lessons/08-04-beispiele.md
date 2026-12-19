---
title: Przykłady rozwiązań wirtualizacji
chapter: 08-virtualisierung
lesson: 08-04-beispiele
order: 4
machine_translated: true
---
### Oracle VirtualBox

Oracle VirtualBox to hiperwizor typu 2, który pierwotnie oferował tylko wirtualizację x86 z obsługą gospodarza, od wersji 7.1 jest jednak również dostępny dla gospodarzy MacOS/ARM. VirtualBox oferuje wiele konfiguracji sieci wirtualnych (NAT, Bridged, Host-only, Internal) oraz akcelerację 3D przez Guest Additions dla popularnych gości.

### QEMU

QEMU to wolny emulator i wirtualizator z dynamiczną Binary Translation. Obsługuje szeroki zakres architektur, w tym ARM (32-bit i 64-bit), Raspberry Pi, MIPS, x86/x86_64 i SPARC. QEMU może uruchamiać systemy operacyjne dla różnych architektur i obsługuje debugowanie trybu jądra z EXDI.

### Linux Containers (LXC)

Linux Containers[^fn1] (LXC) to lekki sposób na udostępnienie w systemie Linux kilku środowisk systemowych, które mogą być wzajemnie izolowane i współdzielić jądro Linux systemu gospodarza. LXC składa się z zestawu narzędzi i bibliotek oraz wykorzystuje Kernel Namespaces, AppArmor/SELinux, chroots oraz cgroups, aby udostępniać odseparowane środowiska systemowe.

Kontenery co prawda wykorzystują jądro systemu gospodarza, dzięki czemu mogą również uzyskiwać dostęp do sprzętu gospodarza, nie muszą jednak używać tej samej dystrybucji Linuksa. Możliwe jest uruchomienie na gospodarzu Debian kilku kontenerów LXC z RedHat Linux, pod warunkiem że wszystkie współpracują z wersją jądra gospodarza.

LXC jest częścią wszystkich popularnych dystrybucji Linuksa i zazwyczaj dostarczany jest z zestawem szablonów, za pomocą których można tworzyć LXC z różnymi dystrybucjami Linuksa.

:::try{title="Tworzenie i uruchamianie LXC"}
Jeśli narzędzia LXC są zainstalowane, można łatwo tworzyć i używać kontenerów LXC.

Tworzenie kontenera o mało sensownej nazwie `test`, przy czym dystrybucję można wybrać z listy (`-P` można również pominąć):
`# lxc-create -n test -t download -P /pfad/zum/containerlager`

Uruchamianie kontenera:
`# lxc-start -n test -P /pfad/zum/containerlager`

Zatrzymywanie kontenera:
`# lxc-stop -n test -P /pfad/zum/containerlager`

Zazwyczaj kontenerowi nie przydziela się hasła root. Możemy z systemu gospodarza dołączyć się do powłoki root kontenera:
`host# lxc-attach -n test`
`test#`

Jeśli chcemy wiedzieć, które kontenery LXC są dostępne na gospodarzu i jaki mają status, możemy użyć `lxc-ls -f`.
:::

### FreeBSD Jails

FreeBSD Jails to rozszerzenie chroot, wywołania systemowego służącego do zmiany katalogu root procesu i wszystkich procesów potomnych. Umożliwia to stworzenie dla procesu iluzji własnego systemu. Systemy BSD Unix uniemożliwiają procesowi opuszczenie środowiska chroot, tworząc w ten sposób »więzienie« dla procesów.

[^fn1]: [https://linuxcontainers.org](https://linuxcontainers.org)

:::quiz{src="08-04-beispiele.quiz.json"}:::
