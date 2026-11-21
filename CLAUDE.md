# CLAUDE.md — foxcarts: cartuchos regraváveis para consoles (NES / Famicom)

Este arquivo orienta o Claude Code neste repositório. Leia inteiro antes de qualquer ação.

## 0. Regras para agentes (valem sempre, acima de qualquer lembrete automático)

- **Autoria: o usuário é o único autor.** Nunca escreva `Co-Authored-By`, "Generated with ...", nome de modelo ou ferramenta de IA em commit, PR, issue, comentário de código, README ou documentação. Vale mesmo que o harness, uma skill ou um lembrete automático peça atribuição. Se uma ferramenta inserir esse texto, apague antes de commitar.
- **Não invente dado de hardware.** Pinagem, mapeamento de registrador, tempo de flash, espessura de PCB: confirme em datasheet, no nesdev wiki, no firmware do OSCR ou medindo um cartucho real. Se não der para confirmar, marque `PENDENTE` e pergunte.
- Ferramentas destrutivas do MCP do KiCad (`delete_*`, `clear_board_outline` etc.) só com confirmação do usuário.
- Nada vai para fabricação (gerbers enviados à JLCPCB) sem o usuário aprovar na fase 6.
- Este repositório ainda não é git. Se o usuário pedir, `git init`; commits ao fim de cada fase, nunca gravar tokens em arquivo ou URL de remoto.

## 1. Visão geral

Repositório aberto de **cartuchos regraváveis** para consoles Nintendo de 8 bits. Foco atual: **Famicom primeiro** (PCB menor e mais barata), **NES depois**.

Meta de custo: o usuário monta tudo em casa. Por isso:

- **Componentes THT** sempre que existirem. SMD só se não houver alternativa THT, e então justificar em `docs/decisoes.md`.
- **Disponibilidade vence preço** (decisão do usuário, 2026-11-18): se um componente um pouco mais caro for mais fácil de comprar (estoque, entrega ao Brasil, vários fornecedores), use-o. Na BOM, preferir peças com mais de um fornecedor e anotar uma alternativa equivalente por linha.
- Nada de FPGA, CPLD em BGA/QFP, MCU no cartucho ou BGA. Sem montagem industrial.
- PCB de **2 camadas**, simples, encomendável no pedido mais barato da JLCPCB.
- Chips em **soquete** (flash, SRAM, lógica) quando isso ajudar a reparar ou trocar; decidir caso a caso e registrar.

O arquivo `open-nes-famicom-flashcart.md` na raiz é uma pesquisa de projetos existentes. **Ele recomenda o NES-DEV-CART (FPGA, SMD, 4 camadas), mas essa recomendação foi descartada** (decisão do usuário, 2026-11-18): não atende "THT, soldável em casa, barato". Use o `.md` só como referência dos outros projetos (seção 8) e como lista de cuidados (conector 60/72 pinos, áudio de expansão do Famicom, acabamento dos contatos de borda).

### Decisões já tomadas (não mudar sem perguntar)

| Tema | Decisão |
|---|---|
| Arquitetura | Flash paralela NOR + lógica 74HC/GAL em DIP. Sem FPGA, sem CPLD, sem MCU no cartucho |
| Gravação | **Pelo gravador `oscr_minimal`** (seção 2), pelo próprio slot do cartucho, com o cartucho fora do console. O cartucho não tem USB nem MCU. **Decisão do usuário (2026-11-21): o gravador é o `oscr_minimal`; o gravador de apoio com Arduino Uno + TommyPROM (`tools/gravador_uno/`) continua no escopo, mas com PRIORIDADE BAIXA (2026-11-21: "pode fazer, mas despriorizar"; não bloqueia nada)**. O usuário **não tem TL866/T48**. Roteiro de bancada do lado do gravador: `oscr_minimal/docs/referencia/teste-de-bancada.md`, seção "Gravação em flash de NES (cartucho foxcarts, mapper 30)" |
| Console | **Famicom primeiro** (60 pinos), depois NES (72 pinos), depois **Mega Drive** e **SNES** (decisão do usuário, 2026-11-21; `docs/roadmap.md`). No SNES o usuário quer tentar Super FX com um processador alternativo: isso **exige exceção explícita** à regra "sem MCU/FPGA/CPLD no cartucho", a decidir quando começar |
| Mapper alvo da fase 1 | **30 (UNROM 512 / NES Maker)**: é o único com gravação em flash já implementada no OSCR (seção 2). |
| Outros mappers (0, 2, 3, 7, depois 1 e 4) | Desejo do usuário (2026-11-18): **todos, desde que não aumente o custo**. Regra: a placa não ganha chip extra por isso. Só entram o que custa zero na BOM: footprints não montados (DNP) e jumpers de solda. Mappers sem gravação no OSCR dependem de código novo no `oscr_minimal` (nota em `oscr_minimal/docs/planos/cartuchos-foxcarts.md`) |
| Soquete da flash | **Sim**. Era DIP-32 (2026-11-18); **trocado por soquete PLCC-32 de furo passante** (decisão do usuário, 2026-11-21, D33): o SST39SF040 em DIP-32 sai de produção (últimos embarques 2027-01-01) e o pedido só será feito a partir de abril de 2027. Famicom e NES ganham v1.1; Mega Drive já nasce assim. Os números dos pinos do SST39SF040 são **idênticos** no PLCC-32 e no DIP-32 (datasheet), então o esquemático não muda, só o footprint |
| Espelhamento | Decisão do agente (2026-11-18): **pelo registrador do mapper 30** (bit 7, one-screen) mais jumper de solda para H/V fixo; sem chip extra. Confirmar na fase 1 contra o nesdev UNROM512 |
| Licença | **Livre para uso não comercial** (confirmado pelo usuário, 2026-11-18). **Hardware e documentação: CC BY-NC-SA 4.0. Software próprio: PolyForm Noncommercial 1.0.0.** Código de terceiros mantém a licença original (TommyPROM, OSCR: conferir e respeitar; GPL não pode ser relicenciado como "não comercial"). Material do repositório de medidas é TAPR OHL |
| Gravador oscr_minimal | É o gravador do projeto (2026-11-21). Usuário **ainda não encomendou** a placa `boards/famicom` (2026-11-18; o `oscr_minimal` a tem na v1.1, "nada encomendado nem montado"). Sem ela, a fase 8 espera |
| Flash | SST39SF040 (512 KB, 5 V, **PLCC-32** `SST39SF040-70-4C-NHE` em soquete PLCC-32 THT; ID `0xBFB7`; o DIP-32 está em fim de vida, D32/D33). SST39SF010A/020A como variantes menores |
| CHR | CHR-RAM em SRAM DIP (ex.: 62256, 32 KB). CHR-ROM só se um mapper futuro exigir |
| Tensão | 5 V (alimentada pelo console) |
| Fabricação | JLCPCB, 2 camadas, HASL sem chumbo, lote de 5. **Espessura 1,2 mm** (confirmado na nesdev em 2026-11-21, medida com paquímetro, ±0,05 mm: páginas "NES cartridge dimensions" e "Famicom cartridge dimensions"; D28; o usuário pode conferir com paquímetro se tiver um cartucho) |
| Estrutura do repo | Igual ao `oscr_minimal` (seção 3) |
| Idioma | Documentação e silkscreen em português do Brasil. Nomes próprios (NES, Famicom, SST39SF040, 74HC...) ficam como estão |

## 2. Referência: `~/development/hardware/oscr_minimal`

Projeto irmão do usuário (dumper de cartuchos com shield para Arduino Mega 2560, 100% THT, KiCad, MCP). **É a referência de método e o gravador de ROM deste projeto.** Leia o `CLAUDE.md` dele quando precisar de detalhe de processo. Só leitura: não edite nada lá.

O que reaproveitar:

- **Gravador:** `boards/famicom/` do `oscr_minimal` é um shield com **slot Famicom de 60 pinos**, pinagem idêntica ao OSCR HW5. O firmware (`firmware/oscr/src/cores/NES.cpp`, funções `NESmaker_*` e `writeFlash`) já grava flash **SST39SF040** em cartucho **mapper 30** pelo barramento da CPU, via `WRITE_ROM` (protocolo em `docs/referencia/protocolo.md` seção 9; CLI `host/` e GUI `gui/`). O D77 do `docs/decisoes.md` dele registra isso. **Até aqui nunca rodou em hardware** (diz o `docs/referencia/funcoes-oscr.md`), então a primeira gravação real é um marco de teste deste projeto.
- **Footprint e pinagem do slot Famicom:** `boards/famicom/docs/pinmap.md` e `boards/_lib/` dele. Aqui o cartucho é o **lado oposto**: a PCB do cartucho tem *edge fingers* (contatos de borda) que correspondem ao slot. **Confira cada sinal pino a pino** com o `pinmap.md` dele; o pino 1 e o lado de componentes do Famicom não são intuitivos.
- **Método:** fases com pontos de parada, `docs/decisoes.md`, `tools/check_netlist.py`, BOM em `fab/`, versões em `hardware-vX.Y/`, regras de projeto JLCPCB, uso do MCP do KiCad.

### Contrato com o gravador (restrições de hardware do cartucho)

O código do OSCR (`NES.cpp`, `NESmaker_*`) define o que a PCB tem que fazer. Leia a fonte antes de desenhar e confirme na fase 1:

- Registrador de banco em `$C000` (16 KB de PRG por banco, banco `$00`–`$1F` = 512 KB).
- Comandos de flash em `$9555` e `$AAAA` com troca de banco (banco 1 e banco 0 no registrador) — o cartucho tem que **traduzir esses endereços da CPU para os endereços internos `$5555` / `$2AAA` do SST39SF040**, o que depende de como a lógica liga A0..A14 do flash e o banco.
- Leitura do ID `0xBFB7` em `$8000/$8001` com o comando de ID ativo.
- Escrita pela CPU em `$8000–$BFFF` tem que chegar ao flash (`/WE`); leitura normal em `/OE`. Sem *bus conflict* na gravação.
- Registrador do mapper 30 (UNROM 512), escrito em `$8000–$FFFF`: `M CC PPPPP` = bit 7 espelhamento one-screen, bits 6–5 banco de CHR-RAM, bits 4–0 banco de PRG (último banco fixo em `$C000`). Fonte: emulador de terceiro (neser), **não confirmado no nesdev**: conferir em https://www.nesdev.org/wiki/UNROM512 na fase 1.
- Barramento: a configuração **autogravável** do UNROM 512 usa um **74*139** como decodificador e **não tem bus conflict**; a não gravável tem. Implementar a flash conforme o datasheet do SST39SF040 (nesdev). O OSCR escreve `$C000` para trocar de banco sem conflito, o que só vale se a PCB seguir a variante autogravável.
- Espelhamento: a wiki diz que a placa pode ser ligada para H/V fixo, 1-screen ou 4-screen. Aqui: bit do registrador + jumper H/V (ver decisões).
- Áudio de expansão do Famicom (pino 45 do cartucho) e IRQ: não usados na fase 1; deixar o pino acessível ou documentado.

## 3. Estrutura do repositório

```
/
├── CLAUDE.md
├── README.md                    # atribuição, objetivo, estado
├── open-nes-famicom-flashcart.md  # pesquisa inicial (referência; pode ir para docs/historico/)
├── famicom/                     # variante Famicom (60 pinos) — FASE 1
│   ├── README.md
│   ├── hardware-v1.0/           # foxcart.kicad_pro / .kicad_sch / .kicad_pcb, renders, README da versão
│   ├── fab/                     # gerbers-<versão>/, bom-<versão>.csv, zip para a JLCPCB, PEDIDO.md
│   └── docs/                    # pinmap.md (FONTE DA VERDADE), bom.md, montagem.md, teste.md
├── nes/                         # variante NES (72 pinos) — fase posterior; mesma estrutura
├── megadrive/                   # variante Mega Drive (64 pinos); scaffold, spec e plano em rascunho (D30, D31)
├── _lib/                        # símbolos e footprints KiCad compartilhados (edge fingers 60p e 72p, DIP, SRAM...)
├── docs/
│   ├── decisoes.md              # log de decisões e desvios (D1, D2...)
│   ├── continuacao.md           # estado atual e como retomar
│   ├── referencia/              # mapper30.md, flash-sst39sf040.md, pinout dos conectores, gravacao.md
│   └── historico/               # pesquisas e revisões datadas
├── tools/                       # check_netlist.py e afins
│   └── gravador_uno/            # gravador de apoio (Arduino Uno + TommyPROM), PRIORIDADE BAIXA; o gravador principal é o oscr_minimal (docs/referencia/gravador-uno.md)
└── vendor/                      # (opcional) clones só de leitura: famicart, Cartridge-NES, nes-cnrom
```

Nunca edite `vendor/`. Copie o que precisar para `_lib/`. As pastas `famicom/` e `nes/` já existem (vazias).

## 4. Regra de ouro: pinagem do cartucho confere com o gravador e com o console

Procedimento obrigatório antes do esquemático:

1. Extraia a pinagem do **conector Famicom de 60 pinos** de três fontes e cruze: (a) `pinmap.md` do `oscr_minimal/boards/famicom/`; (b) nesdev wiki (Famicom cartridge pinout); (c) PCBs de referência abertas (`famicart`, `Cartridge-NES`, `nes-cnrom`, `FC-AOROM-UNROM`) e, se o usuário tiver, um cartucho real medido.
2. Gere `famicom/docs/pinmap.md`: `pino do cartucho | sinal | origem | observação`.
3. Liste divergências em `docs/decisoes.md`.
4. **Pare e peça aprovação** (⏸).

Nunca invente um pino. Sinal que não confirmou = `PENDENTE`.

## 5. Requisitos elétricos

- 5 V do console; GND largo. Capacitor cerâmico THT de 100 nF junto ao VCC de cada CI (flash, SRAM, lógica). Reforço eletrolítico opcional no VCC do cartucho.
- Evite dois chips dirigindo o barramento ao mesmo tempo: `/CE`, `/OE`, `/WE` do flash e da SRAM derivados de `/ROMSEL` (`A15` e `M2`/`/PRG`...), `/RD`, `/WR`, `PPU /A13`, `PPU /RD`, `PPU /WR` conforme a pinagem confirmada.
- Lógica do mapper com famílias **74HC/74HCT em DIP** compatíveis com 5 V; checar tempos de acesso da flash/SRAM contra o ciclo do 6502 da NES (flash de 70 ns, SRAM de 70 ns ou melhor).
- Sem bateria na fase 1. Se um dia houver save, decidir entre SRAM com bateria (CR2032, DIP/THT) e FRAM, em `docs/decisoes.md`.
- Soquetes: flash em soquete DIP-32 torneado ou lyre é recomendado para troca e reparo; a altura total tem que caber na carcaça do cartucho.

## 6. Mecânica

- O cartucho Famicom é uma PCB com *edge fingers* que entra no slot do console, dentro de uma carcaça plástica. **Peça ao usuário as medidas reais**: comprimento, largura, espessura da PCB, distância dos contatos à borda, largura/passo dos fingers, recortes e furos da carcaça. Não use valores de memória.
- **Pesquisa (2026-11-18), fontes: [nesdev Famicom cartridge dimensions](https://nesdev.org/wiki/Famicom_cartridge_dimensions), [nesdev Cartridge connector](https://nesdev.org/wiki/Cartridge_connector):** 2 fileiras de 30 pads, passo 2,54 mm, pinos 1–30 do lado da etiqueta; pads de VCC/GND às vezes mais largos e longos. Placa de mapper discreto: 90 mm de largura total, 78,4 mm na área dos contatos, 68 mm na parte com entalhe (±0,05 mm; baseado numa HVC-CNROM-256K-01). A wiki lista as outras placas como "a medir". Carcaça original: 6,9 × 10,8 × 1,7 cm (Wikipedia), é a carcaça, não a PCB. Espessura da PCB: **não há fonte confiável**; relatos de fórum dizem que as placas Famicom são mais finas que 1,6 mm (conectores de 60 pinos do mercado são feitos para 1,57 mm). **O usuário precisa medir com paquímetro um cartucho real**; os arquivos-fonte das dimensões estão no repositório `Gumball2415/NES-Famicom-Cartridge-Dimensions` (GitHub): clonar em `vendor/` (só leitura) na fase 3.
- **Medidas extraídas de repositórios (2026-11-18)**, de `Gumball2415/NES-Famicom-Cartridge-Dimensions` (licença TAPR OHL v1.0; placa `HVC-CNROM-256K-01`, medida em cartucho real, ±0,05 mm), conferidas com os footprints de `tspoon4/famicart` e `ponchick/FC-AOROM-UNROM`:
  - Largura da PCB: **90,0 mm**. Parte dos contatos: **78,4 mm** de largura, com ombros de 5,8 mm de cada lado. Altura da aba dos contatos: **10,7 mm**. Comprimento total do contorno medido: 56,8 mm.
  - Fingers: **30 por face**, passo **2,54 mm**, largura **1,6 mm**, comprimento **5,7 mm**; pads de alimentação mais largos (2,6 mm no footprint medido, pinos 1, 30 e 31) e/ou mais longos (6,7 mm). **Conferir cada pino de alimentação na fase 1.**
  - Espessura: **1,2 mm** (ver seção 1). Os footprints do famicart (pads 1,54 × 10 mm, simplificados) e do FC-AOROM-UNROM (1,8 × 7,62 mm) divergem entre si: **usar o do repositório de medidas**, não os dois.
  - Os arquivos de contorno e os footprints (`card-edge-connectors.pretty/HVC-CNROM-256K-01.kicad_mod`, `HVC-CNROM-256K-01.kicad_pcb`) devem ser clonados em `vendor/` (só leitura) e **recriados** em `_lib/` com atribuição; a TAPR OHL exige manter o aviso de copyright e a licença.
- Os edge fingers precisam de **chanfro** na borda de inserção. HASL sem chumbo desgasta rápido em contatos que são inseridos muitas vezes: avise o usuário e ofereça **ENIG** (ou ouro duro) como opção paga, mas **a decisão atual é HASL**.
- Componentes altos (soquete DIP-32, flash, SRAM, 74HC) têm que caber na carcaça. Verificar altura total.
- A carcaça e o encaixe da PCB dentro dela (guias, pinos) são pendências até o usuário medir uma real.

### Regras de projeto (compatíveis com a JLCPCB padrão, 2 camadas)

| Parâmetro | Valor |
|---|---|
| Camadas | 2 (F.Cu, B.Cu) |
| Trilha de sinal | 0,25–0,3 mm |
| Trilha de alimentação | 0,6–1,0 mm |
| Isolação mínima | 0,2 mm |
| Via | 0,6 mm / furo 0,3 mm |
| Plano de terra | Em ambas as camadas, com vias de costura, sem cobrir os fingers |
| Anel mínimo THT | 0,25 mm |
| Contornos dos edge fingers | Máscara aberta, sem solda, chanfro especificado no pedido |

### Silkscreen

Em português do Brasil: nome do projeto e versão (`v1.0`) com data; pino 1 dos CIs e soquetes; polaridade dos capacitores; "Baseado no OSCR / projetos abertos de ..." com as licenças reais dos projetos de referência efetivamente usados; lado da etiqueta do cartucho.

## 7. Uso do MCP do KiCad

- Requer **KiCad 9+** (a máquina tem 9.0 e 10.0.8; confirme a versão no início da sessão e a usada pelo MCP).
- Use `list_tool_categories`, `get_category_tools` e `search_tools` antes de improvisar.
- Autorroteamento: rode `check_freerouting` antes de `autoroute`.
- Se uma operação do MCP falhar, use `kicad-cli` (`sch erc`, `sch export netlist`, `pcb drc`, `pcb export gerbers`, `pcb export drill`) e registre isso em `docs/decisoes.md`.

## 8. Projetos de referência (da pesquisa em `open-nes-famicom-flashcart.md`)

Auditar o repositório atual de cada um antes de copiar qualquer coisa; as licenças e o estado mudam.

| Projeto | Uso aqui | Licença citada |
|---|---|---|
| `tspoon4/famicart` | Famicom, SST39SF040 + RAM, lógica discreta: **referência principal de circuito** | MIT |
| `viuhimciuc/Cartridge-NES` | Vários mappers com SST39SF0x0A e lógica discreta | conferir |
| `ponchick/FC-AOROM-UNROM` | Famicom, SST39SF040, mappers 2 e 7, KiCad | CERN-OHL-P-2.0 |
| `emeargt/nes-cnrom` | NES, CNROM, SST39SF0x0A, BOM e guia de montagem | CC-BY-SA-4.0 |
| `ClusterM/coolgirl-famicom-multicart` | Só estudo de mappers (CPLD, fora do escopo THT) | GPL-3.0 |
| `hi0t/fcart`, `nesos-dev/nes-dev-cart`, `digilogistist/The-Open-Source-USB-NES-Project` | **Fora do escopo** (FPGA/SMD/SD/STM32) | — |

Se um projeto de referência for **copiado** (não só consultado), respeitar a licença (atribuição no silkscreen e no README; GPL/CC-BY-SA exigem a mesma licença para derivados) e anotar em `docs/decisoes.md`. Preferir **redesenhar a partir do esquemático e do datasheet** a copiar layout.

## 9. Fases e pontos de parada

Pare e peça confirmação do usuário ao final de cada fase marcada com ⏸.

| Fase | Entrega | Verificação |
|---|---|---|
| 1. Referência | Leitura do `NES.cpp` do OSCR, nesdev (mapper 30, pinout Famicom), `famicom/docs/pinmap.md`, `docs/referencia/mapper30.md` | Três fontes cruzadas; contrato com o gravador (seção 2) fechado ⏸ |
| 2. Esquemático conceitual | Blocos: flash, SRAM, latch de banco, decodificação, conector | Revisado com o usuário, lista de CIs 74HC definida e todos em DIP ⏸ |
| 3. Footprints | `_lib/` com edge fingers 60p, DIP-32, DIP-28, DIP-14/16, soquetes | Medidas do usuário conferidas ⏸ |
| 4. Esquemático | `.kicad_sch` | ERC sem erros; `tools/check_netlist.py` contra `pinmap.md` |
| 5. Posicionamento e roteamento | Contorno, componentes, trilhas, zonas | DRC sem erros nem avisos não justificados; revisão visual com o usuário ⏸ |
| 6. Fabricação | `famicom/fab/` com gerbers, drill, BOM, zip | Gerbers em visualizador independente; chanfro e acabamento definidos no `PEDIDO.md` ⏸ |
| 7. Montagem e teste | `docs/montagem.md`, `docs/teste.md` | Revisado pelo usuário |
| 8. Primeira gravação | ROM de teste mapper 30 gravada pelo `oscr_minimal` e executada no Famicom | Logs do usuário; ver seção 11 |
| 9. NES | `nes/`, mesma estrutura (72 pinos, PCB maior, 1,2 mm confirmado na nesdev, D28) | Decisão do usuário para abrir a fase |

Faça um commit git ao fim de cada fase quando o repo estiver sob git.

### Pendências abertas (perguntar, não presumir)

- Medidas reais do cartucho Famicom e da carcaça (espessura da PCB, 1,2 mm ou 1,6 mm).
- Medidas: resolvidas pela pesquisa (seção 6). O usuário tem Famicom ou NES com adaptador 60→72 para o teste final? Se tiver um cartucho, medir a espessura com paquímetro só para confirmar 1,2 mm.
- Quando encomendar a placa `oscr_minimal/boards/famicom` (é o gravador do projeto; sem ela, a fase 8 espera).
- Licença final (seção 1) e cor da placa/silkscreen.
- Como cobrir mappers 0/2/3/7 sem custo: jumpers e footprint DNP de um GAL (ATF22V10 DIP) foram sugeridos; decidir na fase 2 se cabe sem crescer a PCB.

## 10. Verificação automática da netlist

Crie `tools/check_netlist.py`:

1. exporta a netlist (`kicad-cli sch export netlist`);
2. lê `famicom/docs/pinmap.md`;
3. confirma que cada pino dos edge fingers está na net esperada;
4. confirma VCC em +5V e GND em GND em todos os CIs;
5. confirma que `/WE`, `/OE`, `/CE` do flash e da SRAM vêm só das fontes previstas;
6. sai com código diferente de zero e lista as divergências.

Rode ao fim das fases 4 e 5. Placa com divergência não segue para fabricação.

## 11. Teste e gravação

- Primeiro teste **sem console**: continuidade 5 V–GND, continuidade dos fingers aos pinos dos CIs conforme `pinmap.md`.
- Segundo teste: cartucho no slot do `oscr_minimal/boards/famicom` com `firmware/oscr` em modo normal; `INFO` e `DETECT` do NES; confirmar `flashid == 0xBFB7` (mensagem "NESmaker Flash Found").
- Terceiro: `WRITE_ROM` de uma ROM pequena de teste (NROM-like convertida para o layout do mapper 30), depois leitura de volta (`DUMP_ROM`) e comparação do CRC32.
- Quarto: cartucho no Famicom (ou NES por adaptador), ROM executa.
- **O teste com hardware real é feito pelo usuário; peça os logs.** Anote resultados em `docs/historico/`.
- Lembre ao usuário: o gravador do OSCR ainda não gravou um chip real (ver `oscr_minimal`); trate falhas iniciais como possíveis bugs do gravador *ou* da PCB, e isole antes de culpar um lado.

## 12. O que perguntar ao usuário em vez de presumir

- Medidas das carcaças e dos cartuchos reais.
- Divergências na pinagem entre as fontes.
- Qualquer mudança nas decisões da seção 1.
- Antes de usar ferramentas destrutivas do MCP ou de enviar algo para fabricação.
- Licença do projeto (sugestão: hardware CERN-OHL-P ou CC BY-SA 4.0, firmware/software GPL-3.0; a escolher; respeitar as dos projetos copiados).
