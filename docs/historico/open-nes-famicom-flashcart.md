# Projeto Open NES/Famicom Flashcart

**Documento de consolidação da conversa**\
**Data:** 18 de novembro de 2026\
**Objetivo:** reunir as opções pesquisadas, decisões preliminares,
arquitetura proposta, estimativas e próximos passos para desenvolver um
cartucho gravável por USB para NES e Famicom.

> **Nota de precisão:** este documento consolida as informações
> discutidas na conversa. Os dados técnicos dos repositórios devem ser
> reconferidos diretamente nos arquivos e no histórico atual de cada
> projeto antes de fabricar uma PCB. Em particular, não se deve
> interpretar a existência de USB-C em uma placa como prova de que o
> firmware já oferece gravação de ROM por USB.

------------------------------------------------------------------------

## 1. Objetivo do projeto

Desenvolver ou adaptar um **flashcart open source** para os consoles:

-   Nintendo Entertainment System (NES), conector de 72 pinos.
-   Nintendo Famicom, conector de 60 pinos.

Requisito escolhido: **programação por USB**, preferencialmente sem
retirar o cartucho do console nem remover fisicamente a memória para
gravá-la.

O usuário informou que já possui o hardware, ferramentas e equipamentos
necessários; falta selecionar a PCB/projeto de cartucho adequado.

O objetivo é escolher um repositório com:

-   Arquivos de PCB editáveis (preferencialmente KiCad).
-   Esquemático.
-   Gerbers prontos para fabricação.
-   BOM (lista de materiais).
-   Documentação de montagem.
-   Memória compatível com o método de gravação.
-   Lógica de mapper documentada e expansível.
-   Possibilidade de suportar NES e Famicom.

## 2. Projetos e repositórios mencionados

### 2.1 Famicart

**Repositório:** https://github.com/tspoon4/famicart

Projeto de cartucho de desenvolvimento para Famicom, com memória Flash e
RAM e lógica própria.

Características mencionadas na conversa:

-   Flash SST39SF040 de 512 KB.
-   PRG-RAM de 64 KB.
-   CHR-RAM de 16 KB.
-   Mapper próprio implementado com lógica discreta.
-   Arquivos de PCB e Gerber foram indicados como disponíveis.
-   Licença mencionada: MIT.

**Pontos positivos:**

-   Arquitetura relativamente simples.
-   Boa referência para um primeiro cartucho físico.
-   Usa memória Flash paralela tradicional.
-   Pode ser útil como referência de circuito e organização da PCB.

**Limitações:**

-   Destinado ao Famicom.
-   Mapper próprio e limitado; não equivale a um flashcart universal.
-   É necessário adaptar as ROMs ao mapper/arquitetura do projeto.
-   Não foi confirmado que ofereça gravação USB integrada sem retirar o
    cartucho ou a memória.

### 2.2 Cartridge-NES

**Repositório:** https://github.com/viuhimciuc/Cartridge-NES

Coleção de projetos de cartuchos NES e placas/adaptadores de
substituição de Mask ROM.

Características mencionadas:

-   Referências a memórias SST39SF010A, SST39SF020A e SST39SF040.
-   Projetos com lógica discreta.
-   Projetos associados a MMC1 e MMC3.
-   Projetos KiCad foram mencionados.
-   Foi descrito como uma coleção de placas, não necessariamente um
    flashcart universal.

**Pontos positivos:**

-   Pode oferecer boas referências para diferentes mappers.
-   Útil para estudar substituição de Mask ROM por Flash.
-   Interessante para reproduzir cartuchos específicos.

**Limitações:**

-   É preciso conferir cada subprojeto individualmente.
-   A maturidade, número de revisões e completude dos arquivos devem ser
    auditados.
-   Não foi confirmada programação USB integrada.
-   Não foi confirmada compatibilidade direta com Famicom.

### 2.3 FC-AOROM-UNROM

**Repositório:** https://github.com/ponchick/FC-AOROM-UNROM

Projeto de multicart para Famicom, citado com:

-   Flash SST39SF040.
-   Suporte a jogos/organização baseados em mapper 2 (UNROM) e mapper 7
    (AOROM/AMROM).
-   Seleção de jogos por RESET ou menu, conforme descrição discutida.
-   Projeto KiCad.
-   Licença mencionada: CERN-OHL-P-2.0.

**Pontos positivos:**

-   Projeto relativamente simples.
-   Pode ser útil para estudar cartuchos multicart e lógica de seleção.
-   Bom candidato para análise de PCB e esquemático.

**Limitações:**

-   Não é um flashcart universal.
-   Os jogos precisam ser compatíveis com a arquitetura/mappers
    implementados.
-   Não foi confirmada programação USB integrada.

### 2.4 nes-cnrom

**Repositório:** https://github.com/emeargt/nes-cnrom

Projeto de cartucho NES baseado em CNROM.

Características mencionadas:

-   Reprodução de cartucho NES-CN-ROM-256-05.
-   Memória Flash da família SST39SF0x0A.
-   Esquemático e PCB.
-   BOM e guia de montagem foram mencionados.
-   Licença mencionada: CC-BY-SA-4.0.

**Pontos positivos:**

-   Projeto focado e relativamente simples.
-   Útil como primeiro cartucho de teste para um mapper específico.
-   Pode servir de referência para uma PCB NES com Flash.

**Limitações:**

-   CNROM não representa compatibilidade geral com a biblioteca NES.
-   Não é flashcart universal.
-   Não foi confirmada gravação USB integrada.

### 2.5 COOLGIRL

**Repositório:** https://github.com/ClusterM/coolgirl-famicom-multicart

Projeto de multicart/flashcart Famicom com lógica programável.

Características mencionadas:

-   CPLD Altera/Intel EPM1270T144.
-   Até 128 MB de PRG.
-   CHR-RAM de até 512 KB.
-   Suporte a diversos mappers.
-   Licença mencionada: GPL-3.0.

**Pontos positivos:**

-   Arquitetura mais ambiciosa.
-   Referência importante para implementação de múltiplos mappers.
-   Demonstra uso de lógica programável para controlar bancos de
    memória.

**Limitações:**

-   Não é simplesmente uma PCB para colocar uma memória Flash e gravar.
-   Complexidade maior.
-   Voltado ao Famicom; adaptação ao NES exige projeto de interface
    próprio.
-   O fluxo exato de programação e os arquivos de fabricação devem ser
    conferidos no repositório.

### 2.6 FCART

**Repositório:** https://github.com/hi0t/fcart

Projeto de flashcart Famicom com arquitetura FPGA/ARM.

Características mencionadas:

-   FPGA Lattice MachXO2.
-   ARM para gerenciamento.
-   SDRAM de 8 MB.
-   Carregamento de ROM por cartão SD.
-   Recursos adicionais mencionados, como save states e expansão de
    áudio.

**Pontos positivos:**

-   Arquitetura moderna.
-   Boa referência para separação entre gerenciamento e lógica de
    cartucho.
-   Pode ajudar no estudo de firmware e organização de recursos.

**Limitações:**

-   O fluxo principal descrito é carregamento por SD, não
    necessariamente gravação de uma memória ROM física por USB.
-   A disponibilidade e completude de arquivos de fabricação devem ser
    verificadas antes de adotar a PCB.

### 2.7 NES-DEV-CART

**Repositório:** https://github.com/nesos-dev/nes-dev-cart

Projeto de cartucho de desenvolvimento FPGA para NES.

Características apresentadas na conversa:

-   FPGA Gowin GW5A-25 / módulo Tang Primer 25K.
-   Memória PSRAM de 8 MB.
-   Interface USB-C.
-   FT2232HL.
-   UART para depuração/comunicação.
-   Conversão de níveis lógicos entre 5 V e 3,3 V.
-   PCB de 4 camadas.
-   Conector NES de 72 pinos.
-   Arquivos KiCad, esquemático, Gerbers, BOM, arquivos de
    posicionamento e instruções de fabricação foram mencionados.

**Pontos positivos:**

-   É o projeto mais próximo da ideia de um cartucho de desenvolvimento
    reprogramável por interface USB.
-   Arquitetura FPGA expansível.
-   Tem uma estrutura de arquivos de fabricação aparentemente mais
    completa.
-   Boa base para estudar acesso ao barramento NES e implementação de
    mappers.

**Limitações e ressalvas críticas:**

-   A presença de USB-C não significa, por si só, que o firmware já
    implemente upload de ROM completo por USB.
-   Na auditoria discutida, o roadmap ainda listava trabalho relacionado
    ao controlador PSRAM, interface do barramento NES, mappers NROM,
    UxROM, MMC1 e MMC3 e upload de ROM.
-   Portanto, não deve ser tratado como flashcart universal pronto para
    uso sem auditar o estado atual do firmware.
-   A placa original usa conector NES de 72 pinos; Famicom exige uma
    variante física e elétrica de 60 pinos.
-   Confirmar o modelo exato do FPGA, módulo, PSRAM, interface USB e
    revisões da PCB diretamente no repositório antes de
    comprar/fabricar.

### 2.8 The Open Source USB-NES Project / NES-FASTGFX

**Repositório:**
https://github.com/digilogistist/The-Open-Source-USB-NES-Project

Projeto mencionado como alternativa com STM32F103, firmware USB e
documentação.

**Ressalva discutida:**

-   O USB-NES Lite foi descrito principalmente como interface para
    acessar cartuchos pelo computador.
-   O NES-FASTGFX, associado ao cartucho programável, tinha a gravação
    USB drag-and-drop descrita como futura na documentação consultada.
-   Por isso, não foi escolhido como base principal sem nova auditoria.

------------------------------------------------------------------------

## 3. Comparação resumida

  ---------------------------------------------------------------------------------------
  Projeto          Plataforma     Memória/arquitetura    USB para       Uso recomendado
                   principal      mencionada             gravação de    
                                                         ROM            
                                                         confirmado?    
  ---------------- -------------- ---------------------- -------------- -----------------
  Famicart         Famicom        SST39SF040 + RAM       Não confirmado Cartucho de
                                                                        desenvolvimento
                                                                        simples

  Cartridge-NES    NES            SST39SF010A/020A/040   Não confirmado Referência de
                                                                        cartuchos e
                                                                        mappers

  FC-AOROM-UNROM   Famicom        SST39SF040             Não confirmado Multicart
                                                                        limitado a
                                                                        mappers
                                                                        específicos

  nes-cnrom        NES            SST39SF0x0A            Não confirmado Cartucho CNROM de
                                                                        teste

  COOLGIRL         Famicom        CPLD + memórias        Não confirmado Referência de
                                                         como fluxo USB multicart e
                                                         pretendido     mappers

  FCART            Famicom        FPGA + ARM + SDRAM     Não; fluxo     Referência de
                                                         descrito por   arquitetura
                                                         SD             

  NES-DEV-CART     NES            FPGA + PSRAM           Interface USB  Melhor base de
                                                         presente;      desenvolvimento
                                                         upload         
                                                         completo       
                                                         precisa ser    
                                                         validado       

  Open Source      NES            STM32F103              Não confirmado Interface e
  USB-NES                                                para o         pesquisa
                                                         cartucho       complementar
                                                         FASTGFX        
  ---------------------------------------------------------------------------------------

## 4. Arquitetura técnica discutida

A arquitetura inicialmente proposta separa a programação da ROM e o
funcionamento em tempo real do cartucho.

### 4.1 Blocos funcionais

1.  **Computador / USB**
    -   Aplicação para enviar a ROM.
    -   Interface de usuário para selecionar arquivo, verificar formato
        e iniciar gravação.
2.  **Controlador de programação**
    -   RP2040 foi sugerido como opção para USB e gerenciamento de
        memória.
    -   Pode controlar a programação de uma Flash externa.
    -   Não deve ser usado como substituto direto de lógica de mapper
        com temporização determinística sem demonstrar que atende ao
        barramento.
3.  **Memória de programa**
    -   Flash NOR paralela, por exemplo SST39SF040 de 512 KB, na
        arquitetura mais simples.
    -   Alternativamente, PSRAM/SDRAM em arquitetura FPGA, conforme o
        projeto de referência.
4.  **Lógica de mapper**
    -   CPLD ou FPGA para responder aos sinais da CPU e PPU e controlar
        bancos.
    -   Mappers sugeridos para a primeira fase: 0, 2 e 3.
    -   Mappers posteriores: 1 (MMC1) e 4 (MMC3).
5.  **Memória gráfica e saves**
    -   CHR-RAM para jogos que não usam CHR-ROM.
    -   PRG-RAM para dados de jogo.
    -   FRAM ou SRAM com bateria, conforme a necessidade de
        persistência.

### 4.2 Diagrama conceitual

``` text
                  COMPUTADOR
                      |
                    USB-C
                      |
             CONTROLADOR USB/MCU
                      |
              INTERFACE DE GRAVAÇÃO
                      |
              FLASH / PSRAM / SDRAM
                      |
                 FPGA / CPLD
                /           \
           PRG-RAM         CHR-RAM
                \           /
                 BARRAMENTO NES
                      |
                NES / FAMICOM
```

**Nota:** esse diagrama é conceitual. A arquitetura final deve respeitar
a topologia real do projeto escolhido. No NES-DEV-CART, por exemplo, não
se deve presumir que o RP2040 faça parte da placa: o projeto descrito
usa FPGA e interface FT2232HL. Não misturar componentes de arquiteturas
diferentes sem redesenhar o circuito.

## 5. NES e Famicom: diferenças de hardware

-   NES usa conector de cartucho de 72 pinos.
-   Famicom usa conector de 60 pinos.
-   As pinagens não são intercambiáveis diretamente.
-   O caminho de áudio de expansão do Famicom exige atenção.
-   Sinais de controle, IRQ, CPU e PPU devem ser mapeados corretamente.
-   A variante Famicom precisa ser validada eletricamente; não basta
    alterar o formato do conector.

Uma estratégia possível é manter uma placa lógica comum e desenvolver
duas placas de interface: - Variante NES de 72 pinos. - Variante Famicom
de 60 pinos.

Isso é uma proposta de projeto, não uma característica já comprovada do
NES-DEV-CART.

## 6. Memória e mappers

### Primeira etapa proposta

-   Mapper 0 --- NROM.
-   Mapper 2 --- UxROM.
-   Mapper 3 --- CNROM.

### Segunda etapa proposta

-   Mapper 1 --- MMC1.
-   Mapper 4 --- MMC3.

A lista deve ser tratada como plano de desenvolvimento. A implementação
exige testes de temporização, bancos PRG/CHR, RAM, IRQ, mirroring e
demais particularidades de cada mapper.

### Sobre SST39SF040

A SST39SF040 foi citada em projetos como Famicart e FC-AOROM-UNROM.

-   Capacidade nominal: 4 Mbit (512 KiB).
-   É uma memória Flash paralela.
-   Pode ser uma escolha simples para cartuchos específicos.
-   A compatibilidade depende do mapeamento elétrico, do algoritmo de
    programação e do circuito de seleção/isolamento do barramento.

Uma memória de 512 KB não torna o cartucho compatível com todos os
jogos. Compatibilidade depende também de mapper, PRG/CHR, RAM,
mirroring, IRQ e temporização.

## 7. Programação USB: requisitos elétricos e funcionais

Para um cartucho programável por USB, a PCB e o firmware precisam
resolver:

-   Protocolo USB entre computador e cartucho.
-   MCU ou interface USB apropriada.
-   Controle de escrita na Flash ou carregamento de memória volátil.
-   Isolamento do barramento do console durante a programação, quando
    necessário.
-   Prevenção de dois dispositivos dirigirem simultaneamente as mesmas
    linhas.
-   Compatibilidade dos níveis lógicos de 5 V e 3,3 V.
-   Alimentação e proteção contra retorno de corrente.
-   Verificação de integridade da ROM após gravação.
-   Recuperação segura de gravação interrompida.

**Ponto fundamental:** uma interface USB usada para JTAG, UART ou
depuração não é automaticamente uma interface de upload de ROM. O
firmware precisa implementar o protocolo e a rotina de
armazenamento/carregamento.

------------------------------------------------------------------------

## 8. PCB e fabricação

O usuário informou que já possui hardware e ferramentas; o custo de
fabricação da PCB foi discutido anteriormente.

### Estimativa preliminar mencionada

Para cinco placas simples de duas camadas, 100 × 100 mm, sem montagem
industrial:

-   JLCPCB: valor promocional básico citado de aproximadamente US\$ 2,
    sujeito a alterações.
-   PCBWay: valor básico citado de aproximadamente US\$ 5, sujeito a
    alterações.
-   Estimativa ilustrativa de frete, tributos e ICMS para o Brasil: R\$
    135--265 no total para a encomenda simples.
-   Reserva sugerida para uma encomenda mais ampla de protótipo: R\$
    250--400.

Esses valores **não são cotações atuais nem orçamento garantido**. A
placa NES-DEV-CART foi descrita como PCB de quatro camadas, portanto não
se deve aplicar diretamente a ela o preço de uma PCB simples de duas
camadas.

### Acabamento dos contatos

Para contatos de borda que serão inseridos e removidos repetidamente:

-   Especificar chanfro na borda.
-   Confirmar espessura da placa e tolerância do conector.
-   Considerar acabamento de ouro duro para contatos de inserção.
-   Não presumir que ENIG convencional seja equivalente a ouro duro para
    edge fingers.
-   Conferir com o fabricante a opção específica de acabamento de
    contatos de borda.

### Estratégia de fabricação

Uma proposta econômica é: - Uma placa principal compartilhada, se a
arquitetura permitir. - Uma variante de interface NES. - Uma variante de
interface Famicom. - Montagem manual ou híbrida, conforme os componentes
e o processo disponível.

Essa estratégia ainda precisa ser confirmada pelo desenho elétrico e
mecânico.

------------------------------------------------------------------------

## 9. Seleção recomendada até o momento

### Escolha principal: NES-DEV-CART

**Link:** https://github.com/nesos-dev/nes-dev-cart

Motivos:

-   É o projeto mais próximo de uma plataforma de cartucho de
    desenvolvimento FPGA.
-   Tem interface USB-C.
-   Usa memória PSRAM.
-   Possui documentação de fabricação mencionada na conversa: KiCad,
    esquemático, Gerbers, BOM e instruções.
-   Permite estudar uma arquitetura expansível de mappers.

**Condição para aprovação:** antes de fabricar, auditar a versão atual
do repositório e confirmar que o firmware realiza o fluxo de
carregamento de ROM desejado. A conversa identificou itens do roadmap
ainda pendentes, incluindo interface do barramento, controlador de
memória, mappers e upload. Se ainda estiverem pendentes, será necessário
implementar essas funções.

### Alternativa para estudo de memória Flash: Famicart

**Link:** https://github.com/tspoon4/famicart

Motivos:

-   Projeto mais simples.
-   Flash paralela SST39SF040.
-   Boa referência para uma placa Famicom com memória regravável.

**Condição:** não atende automaticamente ao requisito de gravação USB
integrada e não é universal.

### Alternativa para estudar mappers NES: Cartridge-NES

**Link:** https://github.com/viuhimciuc/Cartridge-NES

Motivos:

-   Referências a SST39SF0x0A.
-   Projetos relacionados a MMC1 e MMC3.
-   Útil para estudar substituição de Mask ROM e circuitos de cartuchos.

**Condição:** auditar cada subprojeto, seus arquivos e o método de
programação.

------------------------------------------------------------------------

## 10. Checklist de auditoria antes de fabricar

### NES-DEV-CART

-   [ ] Confirmar a revisão atual da PCB.
-   [ ] Abrir o projeto KiCad e verificar se todos os arquivos estão
    presentes.
-   [ ] Conferir esquemático e pinagem do FPGA.
-   [ ] Confirmar o modelo exato de FPGA e módulo.
-   [ ] Confirmar modelo, interface e capacidade da PSRAM.
-   [ ] Auditar os Gerbers em um visualizador independente.
-   [ ] Conferir dimensões e posição do conector NES de 72 pinos.
-   [ ] Conferir BOM e disponibilidade dos componentes.
-   [ ] Conferir arquivos de posicionamento de montagem.
-   [ ] Verificar interface USB, FT2232HL e protocolo de comunicação.
-   [ ] Confirmar se existe upload de ROM funcional ou se está apenas
    planejado.
-   [ ] Verificar implementação real dos mappers.
-   [ ] Testar alimentação e conversão de níveis lógicos.
-   [ ] Planejar a variante Famicom de 60 pinos.
-   [ ] Validar áudio de expansão no Famicom.
-   [ ] Não enviar a PCB para fabricação antes de concluir as
    verificações críticas.

------------------------------------------------------------------------

## 11. Próximas decisões

A próxima informação necessária é identificar o hardware que o usuário
já possui, especialmente o FPGA/módulo. Na conversa foi perguntado se já
possui o módulo Sipeed Tang Primer 25K, mas ainda não houve resposta.

Essa informação define se vale: 1. Fabricar a PCB original do
NES-DEV-CART. 2. Adaptar o projeto para outro FPGA já disponível. 3.
Aproveitar apenas a parte mecânica/elétrica e redesenhar o circuito. 4.
Usar uma arquitetura de Flash paralela mais simples.

### Pergunta pendente

**Qual FPGA ou módulo o usuário já possui?**\
Exemplo: Tang Primer 25K, Tang Nano, outro FPGA, ou nenhum FPGA
específico.

------------------------------------------------------------------------

## 12. Links reunidos

  ------------------------------------------------------------------------------------------------------
  Projeto                             Repositório
  ----------------------------------- ------------------------------------------------------------------
  NES-DEV-CART                        https://github.com/nesos-dev/nes-dev-cart

  Famicart                            https://github.com/tspoon4/famicart

  Cartridge-NES                       https://github.com/viuhimciuc/Cartridge-NES

  FC-AOROM-UNROM                      https://github.com/ponchick/FC-AOROM-UNROM

  nes-cnrom                           https://github.com/emeargt/nes-cnrom

  COOLGIRL                            https://github.com/ClusterM/coolgirl-famicom-multicart

  FCART                               https://github.com/hi0t/fcart

  Open Source USB-NES Project         https://github.com/digilogistist/The-Open-Source-USB-NES-Project

  JLCPCB                              https://jlcpcb.com/

  PCBWay                              https://www.pcbway.com/
  ------------------------------------------------------------------------------------------------------

------------------------------------------------------------------------

## Conclusão

A melhor base identificada para investigar um flashcart programável por
USB é o **NES-DEV-CART**, principalmente pela arquitetura FPGA,
interface USB e documentação de PCB.

Entretanto, ele ainda não deve ser considerado um flashcart USB pronto e
universal sem confirmação do estado atual do firmware. A recomendação é
auditar primeiro o repositório, confirmar o fluxo real de upload de ROM
e, só então, fabricar a placa.

Para atender NES e Famicom, será necessário planejar duas interfaces
físicas e validar as diferenças elétricas, especialmente o áudio de
expansão do Famicom.

O objetivo de longo prazo é publicar um projeto reproduzível com: - PCB
e esquemáticos KiCad. - Gerbers. - BOM. - Firmware. - Software de
gravação USB. - Implementações de mappers. - Documentação de montagem e
testes. - Variantes NES e Famicom.
