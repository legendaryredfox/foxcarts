# Especificação — foxcarts Mega Drive (rascunho)

Estado: rascunho de 2026-11-21, **nada pesquisado a fundo nem validado em hardware**. Derivada do `CLAUDE.md` (que prevalece em conflito), do `docs/roadmap.md` (D26) e das decisões D30. Referências no `~/development/hardware` (somente leitura): `md_rewriter` e `oscr_minimal`.

Convenção: **PENDENTE** = dado de hardware que ainda não foi confirmado em fonte primária (regra do `CLAUDE.md` seção 0). **Q-MD#** = pergunta aberta para o usuário (seção 8).

## 1. Objetivo

Cartuchos **Mega Drive / Genesis regraváveis**, montados em casa, que rodam ROMs homebrew e jogos próprios. Gravação feita **fora do console**, por gravador externo (seção 5), pelo próprio conector do cartucho. Mesmo método do Famicom e do NES: PCB de 2 camadas em KiCad, THT onde existir peça, documentação aberta em pt-BR.

Diferença para o Nintendo: o Mega Drive **não tem CIC**. Não há MCU no cartucho (a exceção do NES, D-N1, não se repete).

## 2. Variantes (decisão do usuário, 2026-11-21: D30)

O usuário quer **várias versões**, por capacidade, cada uma com e sem save.

| Variante | ROM | Observação | Faz sentido em THT? |
|---|---|---|---|
| **MD-2** | até 2 MB | 4× SST39SF040 (2 pares) | Sim (estimativa: 4 soquetes DIP-32; cabe, a verificar no layout) |
| **MD-4** | até 4 MB | 8× SST39SF040 ou uma flash de 16 bits | **Duvidoso**: 8 soquetes DIP-32 (≈ 15 × 41 mm cada) não cabem num cartucho de ≈ 90 mm; ver Q-MD1 |
| **MD-8** | até 8 MB | exige mapper (estilo SSF2) acima de 4 MB e flash de 16 bits | Não há flash de 16 bits em DIP que eu conheça (**PENDENTE** pesquisar); provável exceção SMD |
| **MD-10** | até 10 MB | mapa de 10 MB, como o Paprium (precisa responder `/DTACK` em `$800000`–`$9FFFFF`, segundo `oscr_minimal`) | **PENDENTE**: o `oscr_minimal` diz que só ler é realista nesses cartuchos; ver Q-MD2 |

Cada capacidade existe em duas formas: **sem save** (A) e **com save** (B). Nomes sugeridos para pasta e arquivos: `md-2m`, `md-2m-save`, `md-4m`...

**Ordem de trabalho:** MD-2 sem save primeiro (nenhuma exceção às regras do projeto, menor risco); só depois as outras, cada uma sujeita à decisão de exceção (Q-MD1).

## 3. Requisitos funcionais

| ID | Requisito | Fonte / verificação |
|---|---|---|
| M1 | Encaixa e faz contato no slot do Mega Drive e no slot do gravador | Medidas reais **PENDENTE**; teste de continuidade; inserção real |
| M2 | ROM de 16 bits legível pelo 68000 em `$000000`–`$3FFFFF`: dois chips de 8 bits em paralelo (byte alto em D15–D8, baixo em D7–D0), A1–A20 ligados nos endereços do chip, **sem lógica extra no MD-2 além do seletor de par** | `oscr_minimal/boards/16_bits/docs/pinmap.md` (seção Mega Drive, 64 pinos); confirmar na fase M1 |
| M3 | Seleção: usar `/CE0` e `/CAS0` do conector para ROM; `/CAS2` e `/TIME` para save e registradores. **O significado exato de cada um é PENDENTE**: confirmar em fonte primária antes do esquema | fase M1 |
| M4 | O jogo vê cabeçalho `SEGA` em `$100` e checksum válido: é conteúdo da ROM, não hardware | ROM de teste |
| M5 | Presença do cartucho: `/CART` (B32) ligado ao GND | `melhorias-megadrive-hardware.md` (HW-MD-2) |
| M6 | A flash recebe escrita do gravador pelo conector: `/UWR`, `/LWR` ou `/WE` conforme o chip; **escrita pelo 68000 do console não é requisito** | gravador |
| M7 | Flash em soquete (DIP-32) no MD-2, para troca e gravação externa | inspeção |
| M8 | **Variantes com save:** SRAM de 32 KB (62256, DIP-28) no byte baixo, habilitada por `$A130F1` bit 0 e selecionada em `$200000` (**PENDENTE** confirmar mapa); bateria só se o usuário aprovar (Q-MD3) | jogo de teste que lê e escreve save |
| M9 | **MD-8 e MD-10:** mapper de bancos com registradores no espaço `$A130xx` (SSF2: janelas de 512 KB em `$A130F3`–`$A130FF`, segundo o `md_rewriter/docs/CART_SUPPORT.md`) | **PENDENTE** confirmar em fonte primária |

## 4. Requisitos não funcionais

- THT e soquetes sempre que existir peça (CLAUDE.md seção 1). Qualquer SMD precisa de exceção explícita (D-MD).
- 5 V do console; 100 nF junto ao VCC de cada CI; GND largo.
- Flash e lógica compatíveis com o tempo de acesso do 68000 (ciclo de ROM do MD, **PENDENTE** medir ou citar fonte). SST39SF040-70 é candidata.
- Placa de 2 camadas, lote de 5 na JLCPCB, HASL, espessura **PENDENTE**: não herdar o 1,2 mm do Nintendo (lição do D28: verificar a espessura de um cartucho Mega Drive real ou fonte primária).
- Licença: igual ao projeto (CC BY-NC-SA 4.0 hardware). Projetos abertos de Mega Drive (OpenDrive-Genesis, Open-ED, Genesis-FeRAM-Cart) só como referência; **licenças não verificadas por nós**; não copiar layout.
- Idioma: pt-BR.

## 5. Interfaces

- **Conector do cartucho:** 64 contatos (A1–A32, B1–B32; duas fileiras de 32), pinagem em `oscr_minimal/boards/16_bits/docs/pinmap.md` (seção "Mega Drive"), a conferir em três fontes na fase M1. Passo e medidas **PENDENTE** (não assumir 2,54 mm nem a espessura do Nintendo).
- **Gravadores** (decisão do usuário, D30: **os dois, `md_rewriter` primeiro**):
  - **`md_rewriter`** (STM32F103xE a 3,3 V, firmware 1.1, `mdrewriter-cli`): hoje grava cartuchos flash de 16 bits (famílias AMD e SST de 16 bits). **Não grava SST39SF040** (listada como "Planned", 8 bits: verificar a ligação do cartucho, `docs/CART_SUPPORT.md`). Para o MD-2 faltam: entrada na tabela de chips, e o tratamento dos comandos `5555h`/`2AAAh` em **dois chips de 8 bits em paralelo** (os dois recebem o mesmo byte do comando; o ID lido vem repetido nas duas metades). Ainda há o limite de 2 MiB por placa do `boardLimit`. Risco da MCU de 3,3 V a 5 V: o próprio projeto avalia (achado L3 do `HARDWARE_REVIEW.md`: ok com entradas TTL; `PA0`–`PA6` não são tolerantes a 5 V mas só saem).
  - **`oscr_minimal`** (shield `boards/16_bits`, Arduino Mega a 5 V, **ainda não encomendado**): `MdFlash.cpp` nunca rodou em chip; precisa de entrada de chip nova.
  - Mudanças nesses dois repositórios **são tarefas deles** (somente leitura aqui); registrar como notas, como já foi feito em `oscr_minimal/docs/planos/cartuchos-foxcarts.md`.

## 6. Critérios de aceite (por variante)

1. ERC e DRC sem erros; `tools/check_netlist.py --board md` (a criar) sem divergências.
2. Gerbers revisados em visualizador independente; `PEDIDO.md` com espessura confirmada (**PENDENTE**).
3. Continuidade 5 V–GND ok; 5 V nos CIs com o cartucho no gravador.
4. Gravador lê o ID da flash (`BFB7` por byte no MD-2).
5. ROM de teste gravada, relida com CRC32 igual, e executada no Mega Drive real.
6. Variantes com save: save escrito, console desligado e religado, dado lido de volta (com bateria ou como o usuário definir).

## 7. Riscos e premissas

| Risco | Mitigação |
|---|---|
| Muitos chips não cabem em THT além de 2 MB | Decidir cedo a exceção SMD (Q-MD1); MD-2 não depende dela |
| Firmware dos dois gravadores nunca gravou SST39SF040 em pares de 8 bits no MD | Roteiro de bancada; isolar PCB e gravador; começar por leitura de ID |
| Pinagem e sinais `/CE0`, `/CAS0`, `/CAS2`, `/TIME`, `/ASEL` mal entendidos | Fase M1 com três fontes, ⏸; nunca inventar |
| Espessura e passo do conector do MD diferentes do Nintendo | Pesquisar fonte primária e pedir ao usuário que meça um cartucho e a carcaça |
| Mapper SSF2 e Paprium mal documentados; `/DTACK` não ligado no `oscr_minimal` | MD-8 e MD-10 só depois de pesquisa; Q-MD2 |
| Gravador com MCU de 3,3 V em cartucho de 5 V | Ver achado L3 do md_rewriter; conferir no teste de bancada |
| `md_rewriter` só dispõe de uma unidade testada | Usuário confirma que a unidade serve para o teste |

## 8. Perguntas em aberto (para o usuário)

- **Q-MD1 (exceção SMD):** MD-4, MD-8 e MD-10 provavelmente exigem flash de 16 bits em TSOP-48 ou SO (ex. S29GL064N, a do `md_rewriter`), fora da regra THT. Aceitar a exceção para essas variantes? Ou o THT limita o projeto a 2 MB (e, talvez, 4 MB com 8 soquetes)?
- **Q-MD2 (MD-10):** qual o objetivo dos 10 MB? Compatibilidade com um jogo específico (Paprium) ou uma capacidade genérica? O Paprium exige `/DTACK` e, segundo o `oscr_minimal`, só leitura é realista.
- **Q-MD3 (save):** SRAM com bateria (exceção à regra da fase 1), FRAM (cartucho `Genesis-FeRAM-Cart` do soniccd123 como referência, licença a conferir) ou SRAM sem bateria?
- **Q-MD4 (medidas):** o usuário tem Mega Drive e cartuchos originais ou repro para medir (espessura, largura, recortes, carcaça)? Modelo e região do console de teste?
- **Q-MD5 (carcaça):** as variantes maiores podem crescer além do corpo da PCB original (como o NES, D25), se couberem na carcaça?
