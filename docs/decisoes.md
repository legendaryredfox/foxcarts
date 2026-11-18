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

## Divergências de pinagem

- **D-P1 (pino 31):** nesdev diz "5V ou CartridgePresent"; OSCR e famicart ligam a +5V. Plano: +5V; medir cartucho real.
- **D-P2 (pinos 45/46):** OSCR deixa NC; famicart liga 45–46. Plano: ligar com trilha; medir cartucho real.
- **D-P3 (circuito autogravável):** nesdev não descreve o esquema (só cita meia 74LS139). Circuito próprio em `famicom/docs/esquema-conceitual.md`.
- **D-P4 (OSCR `NESmaker_ID`):** lê o ID com A14=1; o datasheet pede A18–A1=0. Possível falha no `DETECT`; testar na fase 8.

## Desvios de ferramenta

- 2026-11-18: `delete_schematic_net_label` (MCP) negado pelo classificador; rótulo `M2` mantido em J1 pino 32 junto com o flag de não conectado. Apagar só com confirmação do usuário.
- 2026-11-18: lib de símbolos do conector criada por script (`_lib/foxcards.kicad_sym`), não pelo MCP; `kicad-cli sym upgrade` normalizou o formato.
- 2026-11-18: `74LS139` e `74LS32` da lib do KiCad usados como símbolo, com valor `74HCT139`/`74HCT32` (mesma pinagem; não há símbolo HCT).
