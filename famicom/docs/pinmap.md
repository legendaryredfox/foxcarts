# Pinagem do conector Famicom (60 pinos): FONTE DA VERDADE do cartucho

Estado: **rascunho de 2026-11-18, aguardando aprovação do usuário (fase 1 ⏸)**. Nada medido em cartucho real.

Fontes cruzadas (coluna `fonte`; `n`=nesdev, `o`=`oscr_minimal/boards/famicom/docs/pinmap.md`, `f`=`vendor/famicart/kicad/famicart_rom.net`):

- **n**: https://www.nesdev.org/wiki/Cartridge_connector (rev. de 2026-08-31). Pinos 1–30 no lado da etiqueta, 31–60 no traseiro.
- **o**: pinagem do slot do gravador (mesma do OSCR HW5).
- **f**: `tspoon4/famicart`, conector `J1` (60 pinos), commit `4b029c0`.

Resultado: os **60 pinos concordam nas três fontes quanto ao sinal**, exceto os itens D-P1 e D-P2 abaixo. Sinais de dados/endereço do `FC-AOROM-UNROM` batem pelo nome de net, mas a pinagem por pino dele **não** foi extraída (terceira fonte parcial; fazer na fase 3 junto com o footprint).

| pino | sinal | face | fonte | observação |
|---|---|---|---|---|
| 1 | GND | lado etiqueta | n,o,f |  |
| 2 | CPU A11 | lado etiqueta | n,o,f |  |
| 3 | CPU A10 | lado etiqueta | n,o,f |  |
| 4 | CPU A9 | lado etiqueta | n,o,f |  |
| 5 | CPU A8 | lado etiqueta | n,o,f |  |
| 6 | CPU A7 | lado etiqueta | n,o,f |  |
| 7 | CPU A6 | lado etiqueta | n,o,f |  |
| 8 | CPU A5 | lado etiqueta | n,o,f |  |
| 9 | CPU A4 | lado etiqueta | n,o,f |  |
| 10 | CPU A3 | lado etiqueta | n,o,f |  |
| 11 | CPU A2 | lado etiqueta | n,o,f |  |
| 12 | CPU A1 | lado etiqueta | n,o,f |  |
| 13 | CPU A0 | lado etiqueta | n,o,f |  |
| 14 | CPU R/W | lado etiqueta | n,o,f | Ligado à flash `/WE` (via lógica); ver mapper30.md |
| 15 | /IRQ | lado etiqueta | n,o,f | Não usado na fase 1; sem ligação |
| 16 | GND | lado etiqueta | n,o,f |  |
| 17 | PPU /RD | lado etiqueta | n,o,f | Ligado ao `/OE` da CHR-RAM |
| 18 | CIRAM A10 | lado etiqueta | n,o,f | Saída do cartucho; vem do jumper H/V ou do bit 7 (D8) |
| 19 | PPU A6 | lado etiqueta | n,o,f |  |
| 20 | PPU A5 | lado etiqueta | n,o,f |  |
| 21 | PPU A4 | lado etiqueta | n,o,f |  |
| 22 | PPU A3 | lado etiqueta | n,o,f |  |
| 23 | PPU A2 | lado etiqueta | n,o,f |  |
| 24 | PPU A1 | lado etiqueta | n,o,f |  |
| 25 | PPU A0 | lado etiqueta | n,o,f |  |
| 26 | PPU D0 | lado etiqueta | n,o,f |  |
| 27 | PPU D1 | lado etiqueta | n,o,f |  |
| 28 | PPU D2 | lado etiqueta | n,o,f |  |
| 29 | PPU D3 | lado etiqueta | n,o,f |  |
| 30 | +5V | lado etiqueta | n,o,f | Pad largo de alimentação (conferir na fase 3) |
| 31 | +5V (ver D-P1) | lado traseiro | n,o,f | **D-P1**: nesdev diz "5V ou CartridgePresent, conforme revisão da placa RF"; OSCR e famicart ligam a +5V. **PENDENTE** confirmar medindo um cartucho real |
| 32 | M2 | lado traseiro | n,o,f | Entra na lógica de /ROMSEL e do registrador |
| 33 | CPU A12 | lado traseiro | n,o,f |  |
| 34 | CPU A13 | lado traseiro | n,o,f |  |
| 35 | CPU A14 | lado traseiro | n,o,f |  |
| 36 | CPU D7 | lado traseiro | n,o,f |  |
| 37 | CPU D6 | lado traseiro | n,o,f |  |
| 38 | CPU D5 | lado traseiro | n,o,f |  |
| 39 | CPU D4 | lado traseiro | n,o,f |  |
| 40 | CPU D3 | lado traseiro | n,o,f |  |
| 41 | CPU D2 | lado traseiro | n,o,f |  |
| 42 | CPU D1 | lado traseiro | n,o,f |  |
| 43 | CPU D0 | lado traseiro | n,o,f |  |
| 44 | /ROMSEL | lado traseiro | n,o,f | /ROMSEL = baixo para CPU em $8000–$FFFF (A15 não vai ao conector) |
| 45 | Áudio da 2A03 (console→cartucho) | lado traseiro | n,o,f | **D-P2**: nesdev: áudio da 2A03 chega aqui; OSCR deixa NC; famicart liga 45–46 entre si (passagem). **Plano: ligar 45 a 46 com trilha** (sem isso o console pode ficar sem som). **PENDENTE** confirmar num cartucho real |
| 46 | Áudio para o RF (cartucho→console) | lado traseiro | n,o,f | Ver pino 45 |
| 47 | PPU /WR | lado traseiro | n,o,f | Ligado ao `/WE` da CHR-RAM |
| 48 | CIRAM /CE | lado traseiro | n,o,f | Não ligado à lógica da CHR-RAM; usar para a CIRAM do console |
| 49 | PPU /A13 | lado traseiro | n,o,f | Entra na decodificação da CHR-RAM (PPU A13=0 → CHR) |
| 50 | PPU A7 | lado traseiro | n,o,f |  |
| 51 | PPU A8 | lado traseiro | n,o,f |  |
| 52 | PPU A9 | lado traseiro | n,o,f |  |
| 53 | PPU A10 | lado traseiro | n,o,f |  |
| 54 | PPU A11 | lado traseiro | n,o,f |  |
| 55 | PPU A12 | lado traseiro | n,o,f |  |
| 56 | PPU A13 | lado traseiro | n,o,f |  |
| 57 | PPU D7 | lado traseiro | n,o,f |  |
| 58 | PPU D6 | lado traseiro | n,o,f |  |
| 59 | PPU D5 | lado traseiro | n,o,f |  |
| 60 | PPU D4 | lado traseiro | n,o,f |  |

## Divergências (copiar para `docs/decisoes.md`)

- **D-P1, pino 31:** nesdev lista "CartridgePresent ou 5V, conforme a revisão da placa RF". OSCR e famicart ligam 30 e 31 a +5V. Seguir isso, **mas confirmar** com cartucho real antes de fabricar (se o console dirigir o pino 31, ligar a +5V pode curto-circuitar).
- **D-P2, pinos 45/46:** OSCR deixa NC (o gravador não precisa de som); famicart liga 45 a 46. No Famicom o áudio da 2A03 passa pelo cartucho até o RF, então sem a ligação o console tende a ficar mudo. Plano: trilha 45–46 (sem expansão de áudio na fase 1). **PENDENTE** confirmar.

## Convenções

- Direção ("->", "<-") não foi copiada: o resumo recebido da nesdev usa o ponto de vista do console e não foi reconferido; validar antes de decidir qualquer buffer.
- Nenhum pino foi inventado: todo sinal aqui vem das fontes acima.
