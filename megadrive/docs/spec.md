# Especificação — foxcarts Mega Drive (rascunho)

Estado: rascunho de 2026-11-21, **nada pesquisado a fundo nem validado em hardware**. Derivada do `CLAUDE.md` (que prevalece em conflito), do `docs/roadmap.md` (D26) e das decisões D30. Referências no `~/development/hardware` (somente leitura): `md_rewriter` e `oscr_minimal`.

Convenção: **PENDENTE** = dado de hardware que ainda não foi confirmado em fonte primária (regra do `CLAUDE.md` seção 0). **Q-MD#** = pergunta aberta para o usuário (seção 8).

## 1. Objetivo

Cartuchos **Mega Drive / Genesis regraváveis**, montados em casa, que rodam ROMs homebrew e jogos próprios. Gravação feita **fora do console**, por gravador externo (seção 5), pelo próprio conector do cartucho. Mesmo método do Famicom e do NES: PCB de 2 camadas em KiCad, THT onde existir peça, documentação aberta em pt-BR.

Diferença para o Nintendo: o Mega Drive **não tem CIC**. Não há MCU no cartucho (a exceção do NES, D-N1, não se repete).

## 2. Variantes (decisão do usuário, 2026-11-21: D30, D31)

Várias versões por capacidade, cada uma com e sem save. **Regra do usuário (D31): THT sempre que der; onde não der, SMD, de preferência o mais fácil de soldar em casa** (passo de 1,27 mm, SOP/SOIC, antes de TSOP de 0,5 mm).

| Variante | ROM | Proposta de flash | THT? | Estado |
|---|---|---|---|---|
| **MD-2** | até 2 MB | 4× SST39SF040-70-4C-NHE (5 V, **PLCC-32** em soquete THT, D33), 2 pares de 8 bits | **Sim, todo THT** (soquete de furo passante) | Primeira a fazer |
| **MD-4** | até 4 MB | (a) 1× flash 3,3 V de 32 Mbit em **SOP-44** (como o MD-Flash-Cart-4MB: `29LV320-SOP44` + AMS1117-3.3 + 100 nF, testado pelo autor) ou (b) 4× AM29F800B 5 V em SOP-44 (provável EOL) ou (c) 8× SST39SF040 em THT (não cabe) | SMD fácil (SOP-44, passo 1,27 mm) | **PENDENTE** M1: peça exata, estoque no Brasil e se o 3,3 V aceita o barramento de 5 V sem conversor (README do MD-Flash-Cart-4MB liga direto; conferir os valores máximos do datasheet) |
| **MD-8** | até 8 MB | 1× flash de 64 Mbit (S29GL064N, M29W640, MX29LV640) em **TSOP-48** + mapper estilo SSF2 + conversores de nível (o Open-ED usa SN74LVTH162245) | Não (TSOP-48 de 0,5 mm; sem versão fácil conhecida) | **PENDENTE** M1; exceção SMD aprovada por regra (D31) |
| **MD-10** | até 10 MB, **para homebrew** (D31) | Sem requisito de compatibilidade com Paprium nem `/DTACK`. Opções: 1× chip de 128 Mbit (16 MB, 10 MB úteis) ou 8 MB + 2 MB em dois chips | Não | **PENDENTE** M1 |

Cada capacidade existe **sem save** (A) e **com save** (B; ver M8). Nomes de pasta: `md-2m`, `md-2m-save`, `md-4m`...

**Ordem de trabalho:** MD-2 sem save primeiro (todo THT); MD-2 com save; MD-4; MD-8; MD-10. Cada uma em ciclo próprio (M2 a M8).

## 3. Requisitos funcionais

| ID | Requisito | Fonte / verificação |
|---|---|---|
| M1 | Encaixa e faz contato no slot do Mega Drive e no slot do gravador | Medidas de fontes abertas em `megadrive/docs/medidas.md` (1,6 mm, passo 2,54 mm); confirmar com um cartucho real é opcional; teste de continuidade; inserção real |
| M2 | ROM de 16 bits legível pelo 68000 em `$000000`–`$3FFFFF`: dois chips de 8 bits em paralelo (byte alto em D15–D8, baixo em D7–D0), A1–A20 ligados nos endereços do chip, **sem lógica extra no MD-2 além do seletor de par** | `oscr_minimal/boards/16_bits/docs/pinmap.md` (seção Mega Drive, 64 pinos); confirmar na fase M1 |
| M3 | Seleção: usar `/CE0` e `/CAS0` do conector para ROM; `/CAS2` e `/TIME` para save e registradores. **O significado exato de cada um é PENDENTE**: confirmar em fonte primária antes do esquema | fase M1 |
| M4 | O jogo vê cabeçalho `SEGA` em `$100` e checksum válido: é conteúdo da ROM, não hardware | ROM de teste |
| M5 | Presença do cartucho: `/CART` (B32) ligado ao GND | `melhorias-megadrive-hardware.md` (HW-MD-2) |
| M6 | A flash recebe escrita do gravador pelo conector: `/UWR`, `/LWR` ou `/WE` conforme o chip; **escrita pelo 68000 do console não é requisito** | gravador |
| M7 | Flash em soquete (PLCC-32 de furo passante, D33) no MD-2, para troca e gravação externa | inspeção |
| M8 | **Variantes com save:** SRAM de 32 KB (62256, DIP-28) no byte baixo, habilitada por `$A130F1` bit 0 e selecionada em `$200000` (**PENDENTE** confirmar mapa); **SRAM 62256 em SOP-28 + bateria CR2032** (D31, revisado: a FRAM passa do limite de R$ 12 de diferença); o footprint SOIC-28 também aceita **FM1808B-SG** (FRAM, 5 V, sem bateria) como opção do usuário | jogo de teste que lê e escreve save |
| M9 | **MD-8 e MD-10:** mapper de bancos com registradores no espaço `$A130xx` (SSF2: janelas de 512 KB em `$A130F3`–`$A130FF`, segundo o `md_rewriter/docs/CART_SUPPORT.md`) | **PENDENTE** confirmar em fonte primária |

## 4. Requisitos não funcionais

- THT e soquetes sempre que existir peça (CLAUDE.md seção 1). Qualquer SMD precisa de exceção explícita (D-MD).
- 5 V do console; 100 nF junto ao VCC de cada CI; GND largo.
- Flash e lógica compatíveis com o tempo de acesso do 68000 (ciclo de ROM do MD, **PENDENTE** medir ou citar fonte). SST39SF040-70 é candidata.
- Placa de 2 camadas, lote de 5 na JLCPCB, HASL, espessura **1,6 mm** (Open-ED, MD-Flash-Cart-4MB, smdCart; `megadrive/docs/medidas.md`); **não herdar o 1,2 mm do Nintendo**.
- Licença: igual ao projeto (CC BY-NC-SA 4.0 hardware). Projetos abertos de Mega Drive (OpenDrive-Genesis, Open-ED, Genesis-FeRAM-Cart) só como referência; **licenças não verificadas por nós**; não copiar layout.
- Idioma: pt-BR.

## 5. Interfaces

- **Conector do cartucho:** 64 contatos (A1–A32, B1–B32; duas fileiras de 32), pinagem em `oscr_minimal/boards/16_bits/docs/pinmap.md` (seção "Mega Drive"), a conferir em três fontes na fase M1. Passo 2,54 mm, 32 dedos por face; medidas em `megadrive/docs/medidas.md`; pinagem cruzada em três fontes em `megadrive/docs/pinmap.md` (aguarda aprovação ⏸).
- **Gravadores** (decisão do usuário, D30: **os dois, `md_rewriter` primeiro**):
  - **`md_rewriter`** (STM32F103xE a 3,3 V, firmware 1.1, `mdrewriter-cli`): hoje grava cartuchos flash de 16 bits (famílias AMD e SST de 16 bits). **Não grava SST39SF040** (listada como "Planned", 8 bits: verificar a ligação do cartucho, `docs/CART_SUPPORT.md`). Para o MD-2 faltam: entrada na tabela de chips, e o tratamento dos comandos `5555h`/`2AAAh` em **dois chips de 8 bits em paralelo** (os dois recebem o mesmo byte do comando; o ID lido vem repetido nas duas metades). Ainda há o limite de 2 MiB por placa do `boardLimit`. Risco da MCU de 3,3 V a 5 V: o próprio projeto avalia (achado L3 do `HARDWARE_REVIEW.md`: ok com entradas TTL; `PA0`–`PA6` não são tolerantes a 5 V mas só saem).
  - **`oscr_minimal`** (shield `boards/16_bits`, Arduino Mega a 5 V, **ainda não encomendado**): `MdFlash.cpp` nunca rodou em chip; precisa de entrada de chip nova.
  - Mudanças nesses dois repositórios **são tarefas deles** (somente leitura aqui); registrar como notas, como já foi feito em `oscr_minimal/docs/planos/cartuchos-foxcarts.md`.

## 6. Critérios de aceite (por variante)

1. ERC e DRC sem erros; `tools/check_netlist.py --board md` (a criar) sem divergências.
2. Gerbers revisados em visualizador independente; `PEDIDO.md` com espessura 1,6 mm.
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
| Dimensões do dedo divergem entre fontes (2,0 × 6,5 mm contra 1,52 × 6,0 mm) | Comparar com um terceiro projeto ou medir um cartucho antes do footprint (M3) |
| Mapper SSF2 e Paprium mal documentados; `/DTACK` não ligado no `oscr_minimal` | MD-8 e MD-10 só depois de pesquisa; Q-MD2 |
| Gravador com MCU de 3,3 V em cartucho de 5 V | Ver achado L3 do md_rewriter; conferir no teste de bancada |
| `md_rewriter` só dispõe de uma unidade testada | Usuário confirma que a unidade serve para o teste |

## 8. Decisões do usuário (2026-11-21) e perguntas que sobram

Respondidas (D31):

- **Q-MD1 (SMD):** THT sempre que der; onde não der, SMD, preferindo o mais fácil de instalar.
- **Q-MD2 (10 MB):** levando em conta homebrews. Sem Paprium, sem `/DTACK`.
- **Q-MD3 (save):** o agente escolhe por custo e benefício, com a régua do usuário: **"muito mais caro" = mais de R$ 12 de diferença por cartucho**; abaixo disso, usar o estável. Resultado: SRAM 62256 SOP-28 (cerca de US$ 1,8 a 5 em LCSC/Mouser UK) contra FRAM FM1808B-SG (US$ 8 a 13: Digi-Key UK £7,78, Future US$ 7,85, RS £10,22, LCSC US$ 12,78, Farnell € 9,92), diferença de cerca de US$ 4 a 9, **acima de R$ 12** (cotação não conferida; qualquer cotação plausível passa do limite) e ainda sem impostos de importação. **Escolhido: SRAM + CR2032**. Exceção explícita à regra "sem bateria" da fase 1 (CLAUDE.md seção 5), pedida pelo usuário ao delegar a escolha. O footprint aceita FRAM no lugar da SRAM; o usuário pode montar a FRAM se quiser.
- **Q-MD4 (medidas):** o usuário tem Mega Drive e cartuchos mas pediu para pegar da internet e dos repositórios locais. Feito em `medidas.md` e `pinmap.md`.
- **Q-MD5 (carcaça):** as variantes podem crescer além do corpo original se couberem na carcaça.

Ainda abertas (para a fase M1, sem bloquear o MD-2):

- Dimensões do dedo (2,0 × 6,5 ou 1,52 × 6,0 mm) e altura da carcaça (60 ou 66 mm).
- O significado de `/ASEL`, `/CAS0` e `/CE_HI` (o Sega Retro bloqueou a leitura automática).
- Peça, estoque e tensão de entrada do flash de 4 MB em SOP-44 (MD-4), e a escolha para 8 MB e 10 MB.
- Preço em reais (com importação) de SRAM SOP-28, FM1808B-SG, porta-pilha e CR2032, para fechar a régua de R$ 12.
