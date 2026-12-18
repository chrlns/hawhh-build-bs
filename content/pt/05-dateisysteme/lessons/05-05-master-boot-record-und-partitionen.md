---
title: Master Boot Record e partições
chapter: 05-dateisysteme
lesson: 05-05-master-boot-record-und-partitionen
order: 5
machine_translated: true
---
### Master Boot Record e partições

O Master Boot Record (MBR) é uma área especial no início de uma unidade de armazenamento, que contém informações básicas sobre o particionamento e o processo de inicialização (boot). Ele consiste tipicamente em:

- Um código de bootloader: código executável com o qual o kernel ou (mais frequentemente) loaders de sistema mais poderosos, como o GRUB, são inicializados.
- Uma tabela de partições
- Uma assinatura para identificação do MBR

As partições permitem a divisão de uma unidade de armazenamento física em unidades lógicas, que cada uma pode conter um próprio sistema de arquivos. Isso permite a coexistência de diferentes sistemas operacionais em uma unidade de armazenamento e uma organização mais flexível do espaço em disco.

:::image{src="../media/plattenlayout.svg" alt="Estrutura de uma unidade de armazenamento orientada a blocos: MBR com bootloader e tabela de partições, atrás delas partições e áreas livres" caption="Unidade de armazenamento orientada a blocos: MBR, tabela de partições e partições"}:::

O processo de inicialização clássico (Legacy Boot) começa com o BIOS, que lê o MBR e executa seu código de boot. O código do MBR identifica a partição ativa, carrega seu bloco de boot e transfere o controle para o sistema operacional armazenado nela. Os sistemas modernos utilizam UEFI: este inicia normalmente não pelo MBR, mas pela GUID Partition Table (GPT) e pela partição de sistema EFI; por razões de compatibilidade, porém, o UEFI também pode inicializar a partir de discos MBR (CSM/«Legacy Support»).

Sistemas de arquivos mais modernos, como ext4 ou NTFS, baseiam-se nos princípios fundamentais aqui discutidos e os estendem com funções avançadas, como journaling, criptografia e alocação dinâmica de i-nodes.

:::quiz{src="05-05-master-boot-record-und-partitionen.quiz.json"}:::