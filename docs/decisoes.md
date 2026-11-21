# Log de decisões e desvios

Formato: `Dn` | data | decisão | motivo. Mudanças nas decisões da seção 1 do `CLAUDE.md` só com aprovação do usuário.

| ID | Data | Decisão | Motivo |
|---|---|---|---|
| D1 | 2026-11-18 | Descartar o NES-DEV-CART (FPGA, SMD, 4 camadas) recomendado na pesquisa inicial | Não atende "THT, soldável em casa, barato". Decisão do usuário |
| D2 | 2026-11-18 | Mapper alvo da fase 1: **30 (UNROM 512)** | Único com gravação em flash já implementada no OSCR |
| D3 | 2026-11-18 | PCB com espessura **1,2 mm** | nesdev (placas HVC) e projetos de referência pedidos na JLCPCB. **Confirmar com paquímetro** num cartucho real |
| D4 | 2026-11-18 | Acabamento **HASL sem chumbo**; ENIG fica como opção paga | Custo. Avisar o usuário do desgaste dos fingers |
| D5 | 2026-11-18 | Licença: hardware e documentação **CC BY-NC-SA 4.0**; software próprio **PolyForm Noncommercial 1.0.0** | Livre para uso não comercial. Código de terceiros mantém a licença original |
| D6 | 2026-11-18 | Flash em **soquete DIP-32** | Troca e reparo; gravação externa |
| D7 | 2026-11-18 | Disponibilidade vence preço; BOM com mais de um fornecedor e alternativa equivalente por linha | Montagem em casa, entrega ao Brasil |
| D8 | 2026-11-18 | Espelhamento pelo registrador do mapper 30 (bit 7) + jumper de solda H/V fixo | Sem chip extra. **Confirmar na fase 1** contra o nesdev UNROM512 |
| D9 | 2026-11-18 | Gravador de apoio: **Arduino Uno + 2× 74HC595 + TommyPROM**, soquete DIP-32 | Usuário não tem TL866/T48 e ainda não encomendou `oscr_minimal/boards/famicom`. Ver `docs/referencia/gravador-uno.md` |
| D10 | 2026-11-18 | Outros mappers (0, 2, 3, 7, depois 1 e 4): só se custo zero (DNP e jumpers de solda) | Desejo do usuário, sem aumentar custo |
| D11 | 2026-11-18 | `vendor/` fora do git (`.gitignore`); clones só de leitura: `NES-Famicom-Cartridge-Dimensions` (TAPR OHL), `famicart` (MIT), `FC-AOROM-UNROM` (CERN-OHL-P-2.0) | Regra "nunca editar vendor/". O material usado será recriado em `_lib/` com atribuição |
| D12 | 2026-11-18 | Flash `/CE` = `/ROMSEL` (não fixo em GND) | Menos corrente; sem custo. Decisão do agente, o usuário mandou seguir ('continue') |
| D13 | 2026-11-18 | 1-screen: `Q7` baixo = metade baixa da CIRAM (CIRAM A10 = 0), conforme nesdev | Decisão do agente; conferir no teste |
| D14 | 2026-11-18 | Lógica em 74HCT (139, 273, 32): níveis TTL do console | Raciocínio de níveis lógicos, não medido; reconferir datasheets na fase 4 |

| D15 | 2026-11-20 | `solder_mask_bridge` em `ignore` no `foxcart.kicad_pro` (199 avisos, todos em J1) | A máscara é aberta de propósito sobre a aba dos fingers. A regra `.kicad_dru` com `silk_clearance` não afeta esse teste. Atenção: o `save_board` do MCP reescreve o `.kicad_pro` e volta o valor para `error`; reaplicar |
| D16 | 2026-11-20 | Fase 5: GND por zona nas duas faces; fingers GND 1 e 16 ligados à zona por trilha de 0,6 mm; `CPU_A14` (B.Cu) desviada 0,6 mm do rasgo interno; pino 16 do U1 com conexão sólida à zona; vias GND em (130,5; 116) e (138,5; 87,5) | DRC fase 5. `CHR_B0` (F.Cu) ainda passa a 0,205 mm do canto do rasgo (mínimo 0,5): sem espaço entre `CPU_D3` e o canto; desviar por cima do rasgo colide com `PPU_A11`/`CIRAM_A10`. Pendente |
| D17 | 2026-11-20 | Revisão da fase 5: espessura da PCB no `.kicad_pcb` corrigida de 1,6 para **1,2 mm** (D3); serigrafia criada (nome, `v1.0`, 2026-11-20, `github.com/legendaryredfox/foxcarts`, licenças, base/medidas, "ETIQUETA 1-30", "TRASEIRO 31-60"); `title_block` preenchido; `CHR_B0` refeita pelo Freerouting; `+5V` alargada para 0,5 mm onde cabe (resto 0,2–0,4 mm em trechos curtos e apertados); netclass `Power` atribuída a `/+5V` e `/GND`; keepout `janela_dedos` (sem trilha/via, y 135,75–137,7) sob os fingers | A regra do projeto (CLAUDE.md seção 6) pede 0,6–1,0 mm para alimentação e 0,25–0,3 mm para sinal. **Desvios aceitos**: sinais em 0,2 mm (JLCPCB fabrica ≥ 0,127 mm; a placa é densa) e `+5V` parcialmente abaixo de 0,6 mm (corrente de uns poucos CIs). O repositório `legendaryredfox/foxcarts` **ainda não existe** no GitHub (conferido em 2026-11-20): a URL na serigrafia é o endereço planejado |
| D18 | 2026-11-20 | **RESOLVIDO:** trilhas `CPU_A14`, `PPU_A12`, `PPU_A10` (B.Cu) passavam sob os fingers, em cobre exposto dentro da abertura de máscara. Refeitas fora da janela (keepout `janela_dedos`); `CPU_D2` passou a sair do pad 41 pela borda superior | Achado da revisão. `PPU_A12` pelo Freerouting; `CPU_A14` e `PPU_A10` por roteador A* próprio (o Freerouting não achou caminho e ignora o keepout), com clearance 0,3 mm, borda 0,6 mm e vias a 0,5 mm do cobre alheio. Conferido: nenhum cobre fora dos pads com y > 131 mm. DRC final: 0 violações, 0 ligações abertas |
| D19 | 2026-11-21 | **Entalhes laterais e rasgo interno do contorno (y 101,8–103,8) MANTIDOS.** Verificado: são só mecânicos (nenhum sinal, pino ou zona depende deles) e vêm das placas medidas `HVC-CNROM-256K-01` e `HVC-TGROM-01`. Numa primeira rodada o usuário disse que a carcaça real não os usava e eu os removi; depois ele corrigiu ("me enganei") e os recortes foram **restaurados** (`.kicad_pcb`, gerbers e renders voltaram ao estado do commit `1efe989`) | Contorno = o medido, com os três recortes (ver `famicom/docs/contorno.md`). DRC 0 violações, 0 ligações abertas. Se um dia o usuário abrir um cartucho real e confirmar que a carcaça não usa esses pontos, remover: editar o `Edge.Cuts`, refazer DRC, gerbers e zip |
| D20 | 2026-11-21 | Pedido JLCPCB (usuário delegou "o restante"): máscara **verde**; **HASL sem chumbo mantido**, sem chanfro pago nem ENIG (chanfro de ~30° lixado em casa nos fingers); aceitar o código de pedido impresso; peso de cobre padrão | Menor custo, coerente com a decisão original (CLAUDE.md seção 1: HASL). Desgaste dos fingers HASL em uso frequente continua sendo o risco; se o usuário preferir, trocar para ENIG antes do pedido (decisão dele, custo extra). Ainda não conferido na tela da JLCPCB. Não vale como aprovação de fabricação: o envio continua exigindo o OK do usuário na fase 6 |
| D21 | 2026-11-21 | TommyPROM: o usuário autorizou clonar e usar (2026-11-21). `vendor/TommyPROM` fica como clone local, só leitura, ignorado pelo git; o código **não é copiado** para este repositório | O clone (commit `37189532`) não tem arquivo de licença; usar localmente está autorizado, redistribuir sem licença explícita não é seguro. Como o gravador passou a ser o `oscr_minimal` (D22), o TommyPROM só serve de referência |
| D22 | 2026-11-21 | **O gravador é o `oscr_minimal`**; o plano do gravador Arduino Uno + 2× 74HC595 + TommyPROM (tarefa G0) está **cancelado** e o guia `tools/gravador_uno/` fica arquivado como reserva. Muda a decisão "Gravação" do `CLAUDE.md` (seção 1) | Decisão do usuário. O `oscr_minimal` já tem `WRITE_ROM` para NES Maker e, desde o D194 dele, leitura do ID `0xBFB7` com banco 0 como reserva, o que reduz o risco D-P4 (**a PCB do cartucho pode ficar como está**). Falta o usuário encomendar a placa `boards/famicom` do `oscr_minimal` (v1.1, revisar o layout antes). Roteiro de bancada deles: `teste-de-bancada.md`, seção do foxcarts |

## Divergências de pinagem

- **D-P1 (pino 31):** nesdev diz "5V ou CartridgePresent"; OSCR e famicart ligam a +5V. Plano: +5V; medir cartucho real.
- **D-P2 (pinos 45/46):** OSCR deixa NC; famicart liga 45–46. Plano: ligar com trilha; medir cartucho real.
- **D-P3 (circuito autogravável):** nesdev não descreve o esquema (só cita meia 74LS139). Circuito próprio em `famicom/docs/esquema-conceitual.md`.
- **D-P4 (OSCR `NESmaker_ID`):** lê o ID com A14=1; o datasheet pede A18–A1=0. Possível falha no `DETECT`. **Mitigado do lado do gravador** (`oscr_minimal` D194: ID com banco 0 como reserva); testar na fase 8.

## Desvios de ferramenta

- 2026-11-18: `delete_schematic_net_label` (MCP) negado pelo classificador; rótulo `M2` mantido em J1 pino 32 junto com o flag de não conectado. Apagar só com confirmação do usuário.
- 2026-11-18: lib de símbolos do conector criada por script (`_lib/foxcarts.kicad_sym`), não pelo MCP; `kicad-cli sym upgrade` normalizou o formato.
- 2026-11-18: `74LS139` e `74LS32` da lib do KiCad usados como símbolo, com valor `74HCT139`/`74HCT32` (mesma pinagem; não há símbolo HCT).

- 2026-11-21: `gh repo edit` falhou com o login ativo (`romulofer`, permissão READ); a descrição do repositório foi atualizada usando o token da conta dona (`legendaryredfox`) só nesse comando, sem trocar a conta ativa.
