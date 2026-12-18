---
title: Dispositivos de saída
chapter: 06-eingabeausgabe
lesson: 06-06-ausgabegeraete
order: 6
machine_translated: true
---
### Dispositivos de saída

Os dispositivos de saída são a interface primária entre o computador e o usuário. Aqui consideramos tanto métodos de saída baseados em texto quanto gráficos.

#### Saída em modo de texto

O modo de texto é uma forma básica de saída, usada até hoje em muitos sistemas, especialmente durante a inicialização (boot) ou em ambientes de console. Em PCs x86, tipicamente é usado o VGA Mode 3, que oferece uma resolução de 80x25 caracteres.

A memória de tela em modo de texto é, em geral, um buffer linear que começa no endereço 0xB8000 em sistemas x86. Cada caractere é representado por dois bytes: um byte para o código ASCII e um byte para atributos como cores de primeiro e segundo plano.

#### Interfaces gráficas de usuário

Os sistemas operacionais modernos usam predominantemente interfaces gráficas de usuário (GUIs). Elas baseiam-se no conceito de framebuffer, uma área de memória linear em que cada pixel é representado por seus valores de cor. O framebuffer é mapeado via MMIO no espaço de endereçamento virtual e pode ser escrito com operações de cópia normais.

Um esquema de cores típico é o RGB, em que cada pixel é representado por três bytes (para vermelho, verde e azul). O framebuffer é periodicamente copiado para a memória de vídeo da placa de vídeo para atualizar a exibição.

Sistemas GUI mais complexos, como o X-Window-System, oferecem camadas de abstração adicionais, que permitem que várias aplicações desenhem simultaneamente na tela sem se influenciarem mutuamente.

#### Placas de vídeo e sua arquitetura

As placas de vídeo modernas são sistemas altamente complexos, que vão muito além da simples representação de pixels. Elas são responsáveis por:

- Rendering de gráficos 2D e 3D
- Execução de cálculos SIMD, especialmente para shaders em aplicações 3D ou para treinamento e inferência de modelos de IA
- Codificação e decodificação de vídeo aceleradas por hardware

A programação de placas de vídeo é feita por meio de APIs especializadas como OpenGL, Vulkan ou DirectX. Essas interfaces abstraiam a complexa arquitetura de hardware e permitem que os desenvolvedores usem eficientemente o poder de computação das GPUs modernas. O Vulkan é apenas uma camada de abstração muito fina e permite (e impõe) um acesso muito granular ao hardware.

A integração de placas de vídeo no sistema operacional vai muito além do conceito tradicional de Block- oder Character-Devices. Aceleradores gráficos modernos possuem, além da memória de vídeo, também processadores auxiliares próprios, nos quais rodam sistemas operacionais especialmente adaptados.

:::quiz{src="06-06-ausgabegeraete.quiz.json"}:::