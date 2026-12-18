---
title: Técnicas de acesso
chapter: 06-eingabeausgabe
lesson: 06-03-zugriffstechniken
order: 3
machine_translated: true
---
### Técnicas de acesso

Existem várias técnicas para o acesso a dispositivos de I/O e seus controladores, que diferem em eficiência e complexidade. Os três métodos principais são o acesso baseado em portas, o Memory-Mapped I/O e o Direct Memory Access (DMA).

#### Acesso baseado em portas

No acesso baseado em portas, também conhecido como Programmed I/O, a CPU usa instruções especiais para acessar os registros do controlador. Este método utiliza um espaço de endereçamento de I/O separado, distinto do espaço de endereçamento da memória principal. As instruções típicas são `in` para ler e `out` para escrever dados.

Um exemplo em assembly x86 poderia ser o seguinte:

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

Este código lê 12 bytes (4 x 32 bits) de uma porta de I/O. O acesso baseado em portas é relativamente fácil de implementar, mas exige muito trabalho da CPU.

#### Memory-Mapped I/O

No Memory-Mapped I/O, os registros e a memória do controlador são mapeados no espaço de endereçamento da memória virtual. Isso permite acessar dispositivos de I/O com as mesmas instruções usadas para acessos normais de memória. A vantagem está no tratamento uniforme de operações de memória e de I/O, o que simplifica a programação e potencialmente melhora o desempenho.

Especialmente em dispositivos que possuem áreas de memória próprias, por exemplo placas de vídeo com sua memória de vídeo, o acesso é feito via MMIO.

#### Direct Memory Access (DMA)

O DMA é uma técnica avançada que permite transferir grandes volumes de dados diretamente entre dispositivos de I/O e a memória principal, sem exigir a CPU para cada transferência de dados. Neste método, o sistema operacional entrega ao controlador DMA o endereço inicial e o tamanho da área de memória principal em questão. O controlador DMA então controla de forma autônoma a transferência de dados entre o controlador do dispositivo e a memória principal.

Ao final da operação, o controlador DMA informa o sistema operacional, por meio de uma interrupção, sobre o término da transferência. O DMA é especialmente eficiente para a transmissão de grandes volumes de dados, pois alivia a CPU e permite processamento paralelo.

A escolha da técnica de acesso adequada depende de vários fatores, como o tipo do dispositivo, a velocidade de transmissão necessária e a arquitetura do sistema. Sistemas operacionais modernos frequentemente implementam uma combinação dessas técnicas para otimizar a eficiência das operações de I/O e utilizar os recursos do sistema da melhor forma possível.

:::quiz{src="06-03-zugriffstechniken.quiz.json"}:::