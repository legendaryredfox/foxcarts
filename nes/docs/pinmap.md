# Pinagem do conector NES (72 pinos): FONTE DA VERDADE do cartucho NES

Estado: **rascunho de 2026-11-21, aguardando aprovação do usuário (fase 9, passo equivalente à fase 1 ⏸).** Nada medido em cartucho real.

Fontes cruzadas (coluna `fonte`):

- **n**: https://www.nesdev.org/wiki/Cartridge_connector (rev. de 2026-08-31). Passo 2,50 mm; pinos 1–36 de um lado (o lado "front/top" do conector; **lado da etiqueta do cartucho, lido da esquerda para a direita como 36→1**, segundo a página), 37–72 do outro. A tabela foi extraída por um subagente (reorganizada, não literal): **conferir a página ao revisar**.
- **o**: pinagem do slot do gravador: `oscr_minimal/boards/nes/docs/pinmap.md` (mesma do OSCR HW5; nomes `PRG_*`/`CHR_*` do slot).
- **c**: `emeargt/nes-cnrom` (CC BY-SA 4.0), netlist `NES-CN-ROM-256-05.net`, conector `EDGE1` (72 pinos). Só cobre os pinos que têm rede nomeada; os demais ficam sem nome nessa placa.

Resultado da comparação automática (nome normalizado de cada fonte): **os 72 pinos concordam entre n e o, e entre n e c onde c nomeia o pino**. Sem divergência de sinal. Itens abertos: D-N1 a D-N3 em `docs/decisoes.md`.

| pino | sinal | face | fonte | observação |
|---|---|---|---|---|
| 1 | GND | lado da etiqueta | n,o,c | Pad de alimentação |
| 2 | CPU A11 | lado da etiqueta | n,o,c |  |
| 3 | CPU A10 | lado da etiqueta | n,o,c |  |
| 4 | CPU A9 | lado da etiqueta | n,o,c |  |
| 5 | CPU A8 | lado da etiqueta | n,o,c |  |
| 6 | CPU A7 | lado da etiqueta | n,o,c |  |
| 7 | CPU A6 | lado da etiqueta | n,o,c |  |
| 8 | CPU A5 | lado da etiqueta | n,o,c |  |
| 9 | CPU A4 | lado da etiqueta | n,o,c |  |
| 10 | CPU A3 | lado da etiqueta | n,o,c |  |
| 11 | CPU A2 | lado da etiqueta | n,o,c |  |
| 12 | CPU A1 | lado da etiqueta | n,o,c |  |
| 13 | CPU A0 | lado da etiqueta | n,o,c |  |
| 14 | CPU R/W | lado da etiqueta | n,o,c | Flash `/WE` por lógica (como no Famicom) |
| 15 | /IRQ | lado da etiqueta | n,o | Não usado na fase 1; sem ligação |
| 16 | EXP 0 | lado da etiqueta | n,o | Expansão; sem ligação na fase 1 |
| 17 | EXP 1 | lado da etiqueta | n,o | Expansão; sem ligação na fase 1 |
| 18 | EXP 2 | lado da etiqueta | n,o | Expansão; sem ligação na fase 1 |
| 19 | EXP 3 | lado da etiqueta | n,o | Expansão; sem ligação na fase 1 |
| 20 | EXP 4 | lado da etiqueta | n,o | Expansão; sem ligação na fase 1 |
| 21 | PPU /RD | lado da etiqueta | n,o,c |  |
| 22 | CIRAM A10 | lado da etiqueta | n,o,c |  |
| 23 | PPU A6 | lado da etiqueta | n,o,c |  |
| 24 | PPU A5 | lado da etiqueta | n,o,c |  |
| 25 | PPU A4 | lado da etiqueta | n,o,c |  |
| 26 | PPU A3 | lado da etiqueta | n,o,c |  |
| 27 | PPU A2 | lado da etiqueta | n,o,c |  |
| 28 | PPU A1 | lado da etiqueta | n,o,c |  |
| 29 | PPU A0 | lado da etiqueta | n,o,c |  |
| 30 | PPU D0 | lado da etiqueta | n,o,c |  |
| 31 | PPU D1 | lado da etiqueta | n,o,c |  |
| 32 | PPU D2 | lado da etiqueta | n,o,c |  |
| 33 | PPU D3 | lado da etiqueta | n,o,c |  |
| 34 | CIC toPak | lado da etiqueta | n,o,c | CIC (ver D-N1). No oscr_minimal: `Security3`, NC no gravador |
| 35 | CIC toMB | lado da etiqueta | n,o,c | CIC (ver D-N1). No oscr_minimal: `Security4`, NC no gravador |
| 36 | +5V | lado da etiqueta | n,o,c | +5V (pad de alimentação) |
| 37 | SYSTEM CLK | lado traseiro | n,o | Só no conector de 72 pinos. Sem ligação nesta placa (fase 1); no oscr_minimal vem do Si5351 |
| 38 | M2 | lado traseiro | n,o | Clock da CPU; usado na decodificação do `/ROMSEL` apenas se a lógica precisar |
| 39 | CPU A12 | lado traseiro | n,o,c |  |
| 40 | CPU A13 | lado traseiro | n,o,c |  |
| 41 | CPU A14 | lado traseiro | n,o,c |  |
| 42 | CPU D7 | lado traseiro | n,o,c |  |
| 43 | CPU D6 | lado traseiro | n,o,c |  |
| 44 | CPU D5 | lado traseiro | n,o,c |  |
| 45 | CPU D4 | lado traseiro | n,o,c |  |
| 46 | CPU D3 | lado traseiro | n,o,c |  |
| 47 | CPU D2 | lado traseiro | n,o,c |  |
| 48 | CPU D1 | lado traseiro | n,o,c |  |
| 49 | CPU D0 | lado traseiro | n,o,c |  |
| 50 | /ROMSEL | lado traseiro | n,o,c | `/ROMSEL` direto (no Famicom o pino equivalente é o mesmo sinal) |
| 51 | EXP 9 | lado traseiro | n,o | Expansão; sem ligação na fase 1 |
| 52 | EXP 8 | lado traseiro | n,o | Expansão; sem ligação na fase 1 |
| 53 | EXP 7 | lado traseiro | n,o | Expansão; sem ligação na fase 1 |
| 54 | EXP 6 | lado traseiro | n,o | EXP6: áudio de expansão padrão; deixar acessível, sem ligação na fase 1 |
| 55 | EXP 5 | lado traseiro | n,o | Expansão; sem ligação na fase 1 |
| 56 | PPU /WR | lado traseiro | n,o |  |
| 57 | CIRAM /CE | lado traseiro | n,o,c | Ligado ao 58 no cartucho (CIRAM /CE = PPU /A13), como na `NES-CN-ROM-256-05` |
| 58 | PPU /A13 | lado traseiro | n,o,c | Ver pino 57 |
| 59 | PPU A7 | lado traseiro | n,o,c |  |
| 60 | PPU A8 | lado traseiro | n,o,c |  |
| 61 | PPU A9 | lado traseiro | n,o,c |  |
| 62 | PPU A11 | lado traseiro | n,o,c | **A11 aqui, A10 no 63** (nesdev avisa: invertido na NES). Confere nas 3 fontes |
| 63 | PPU A10 | lado traseiro | n,o,c | Ver pino 62 |
| 64 | PPU A12 | lado traseiro | n,o,c |  |
| 65 | PPU A13 | lado traseiro | n,o,c |  |
| 66 | PPU D7 | lado traseiro | n,o,c |  |
| 67 | PPU D6 | lado traseiro | n,o,c |  |
| 68 | PPU D5 | lado traseiro | n,o,c |  |
| 69 | PPU D4 | lado traseiro | n,o,c |  |
| 70 | CIC +RST | lado traseiro | n,o,c | CIC +RST (D-N1) |
| 71 | CIC CLK | lado traseiro | n,o,c | CIC CLK (D-N1) |
| 72 | GND | lado traseiro | n,o,c | Pad de alimentação |

## Diferenças em relação ao Famicom (60 pinos)

- Mesmos sinais de CPU/PPU/CIRAM; muda a numeração e a face. Pino 37 (**clock do sistema**) só existe na NES.
- **CIC (pinos 34, 35, 70, 71):** o NES de carregamento frontal exige um chip de bloqueio (10NES) no cartucho; o Famicom não tem nada equivalente. Ver D-N1.
- Passo dos contatos: **2,50 mm** (o Famicom usa 2,54 mm). Os conectores comuns de 2,54 mm não servem (a própria nesdev avisa).
- Pinos de alimentação: +5V no 36, GND nos 1 e 72 (confirmar largura dos pads nas medidas, fase 3).
