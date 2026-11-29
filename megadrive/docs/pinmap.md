# Pinagem do conector Mega Drive (64 pinos): cruzamento de fontes

Rascunho de 2026-11-21, revisado em 2026-11-22 com uma **quarta fonte** (HwB, ver abaixo). **Aprovação do usuário: condicional (2026-11-22, "se estiver tudo certo continue"; ver D34).** Nenhuma divergência de pino físico entre as quatro fontes; as diferenças são só de **nome** (listadas abaixo).

## Fontes (todas locais, somente leitura)

1. **`oscr_minimal/boards/16_bits/docs/pinmap.md`** (seção Mega Drive, `megadrive_adapter`; pinagem do OSCR HW5). Coluna "Sinal".
2. **Open-ED** (Krikzz, licença MIT, `md_rewriter/references/repos/open-ed/pcb_src/open-ed-Rev.B.kicad_pcb`): rede de cada dedo, lida pela posição. **Convenção de posição** (verificada: A1 = GND, A2 = 5 V, B1 = SL1, B32 = `/CART`): o pino A*n* e o B*n* ficam em x = 182,515 − 2,54·(n − 1) mm, cada um numa face. Coluna "Open-ED".
3. **MD-Flash-Cart-4MB** (MiGeRA, CERN OHL v1.2, `md_rewriter/references/repos/MD-Flash-Cart-4MB`): rede de cada pad de `CON1`. É só uma placa de ROM: só liga endereço, dados, `/OE`, `/CE`, `/WE`, 5 V e GND (`n/d` = pino sem rede). Os endereços usam numeração de palavra do chip (`/A0` = A1 do 68000). Coluna "MD-Flash-Cart-4MB".

Fonte pública adicional **PENDENTE**: o Sega Retro (página do pinout do cartucho) bloqueou a leitura automática (verificação anti-bot); o usuário pode conferir à mão.

## Tabela

| Pino | Sinal (oscr_minimal) | Open-ED | MD-Flash-Cart-4MB |
|---|---|---|---|
| A1 | GND | GND | n/d |
| A2 | VCC | VCC5 | n/d |
| A3 | A8 | MD_A8 | n/d |
| A4 | A11 | MD_A11 | n/d |
| A5 | A7 | MD_A7 | n/d |
| A6 | A12 | MD_A12 | n/d |
| A7 | A6 | MD_A6 | n/d |
| A8 | A13 | MD_A13 | n/d |
| A9 | A5 | MD_A5 | n/d |
| A10 | A14 | MD_A14 | /A13 |
| A11 | A4 | MD_A4 | /A3 |
| A12 | A15 | MD_A15 | /A14 |
| A13 | A3 | MD_A3 | /A2 |
| A14 | A16 | MD_A16 | /A15 |
| A15 | A2 | MD_A2 | /A1 |
| A16 | A17 | MD_A17 | /A16 |
| A17 | A1 | MD_A1 | /A0 |
| A18 | GND | GND | GND |
| A19 | D7 | MD_D7 | /D7 |
| A20 | D0 | MD_D0 | /D0 |
| A21 | D8 | D8 | /D8 |
| A22 | D6 | MD_D6 | /D6 |
| A23 | D1 | MD_D1 | /D1 |
| A24 | D9 | MD_D9 | /D9 |
| A25 | D5 | MD_D5 | /D5 |
| A26 | D2 | MD_D2 | /D2 |
| A27 | D10 | MD_D10 | /D10 |
| A28 | D4 | MD_D4 | /D4 |
| A29 | D3 | MD_D3 | /D3 |
| A30 | D11 | MD_D11 | /D11 |
| A31 | VCC | VCC5 | +5V |
| A32 | GND | GND | GND |
| B1 | SL1 | AL | n/d |
| B2 | /MRES | HARD_RST | n/d |
| B3 | SR1 | AR | n/d |
| B4 | A9 | MD_A9 | n/d |
| B5 | A10 | MD_A10 | n/d |
| B6 | A18 | MD_A18 | n/d |
| B7 | A19 | MD_A19 | n/d |
| B8 | A20 | MD_A20 | n/d |
| B9 | A21 | MD_A21 | n/d |
| B10 | A22 | A22 | n/d |
| B11 | A23 | A23 | n/d |
| B12 | /YS | YS | n/d |
| B13 | /VSYNC | VSYNC | n/d |
| B14 | /HSYNC | sem rede | n/d |
| B15 | EDCLK | EDCK | n/d |
| B16 | /CAS0 | MD_OE_N | ~{OE} |
| B17 | /CE_0 | MD_CE_LO_N | ~{CE} |
| B18 | /AS | AS | n/d |
| B19 | VCLK | VCLK | n/d |
| B20 | /DTACK | DTAK | n/d |
| B21 | /CAS2 | CAS | n/d |
| B22 | D15 | MD_D15 | /D15 |
| B23 | D14 | MD_D14 | /D14 |
| B24 | D13 | MD_D13 | /D13 |
| B25 | D12 | MD_D12 | /D12 |
| B26 | /ASEL | CE_HI_N | n/d |
| B27 | /VRES | MD_RST_N | n/d |
| B28 | /LWR | MD_WE_LO_N | ~{WE} |
| B29 | /UWR | WE_HI | n/d |
| B30 | /M3 | SMS_MODE | n/d |
| B31 | /TIME | MD_TIME_N | n/d |
| B32 | /CART | GND | GND |

## Diferenças de nome (mesmo pino físico)

| Pino | oscr_minimal | Open-ED | Leitura |
|---|---|---|---|
| B16 | `/CAS0` | `/OE` | Strobe de leitura da ROM (`/OE`). Conferir em fonte pública. |
| B17 | `/CE_0` | `/CE_LO` | Seleção da ROM (`/CE0`). |
| B26 | `/ASEL` | `/CE_HI` | Nome diferente; **significado PENDENTE**. |
| B28 | `/LWR` | `/WE_LO` | Escrita do byte baixo. |
| B29 | `/UWR` | `/WE_HI` | Escrita do byte alto. |
| B30 | `/M3` | `SMS_MODE` | Modo Master System. |
| B2 | `/MRES` | `HARD_RST` | Reset do console. |
| B27 | `/VRES` | `/RST` | Reset do cartucho. O Open-ED exige pull-up de 10 kΩ para gravar o menu pelo FlashKit (`open-ed/readme.md`). |
| B21 | `/CAS2` | `CAS` | Seleção da faixa `$200000` (SRAM/EEPROM). |

## Observações para o projeto

- O pino físico não está em disputa. **Os significados** de `/ASEL`, `/CE_HI`, `/CAS0` e `/DTACK` ficam PENDENTES (spec, M3).
- O MD-Flash-Cart-4MB não usa `/UWR`, `/CAS2`, `/TIME` nem `/ASEL`; o Open-ED usa `/TIME` (registrador em `$A130xx`) e `/LWR`.
- Sem rede no Open-ED: `/HSYNC` (B14).

## Quarta fonte (2026-11-22): Hardware Book (HwB)

[Mega Drive Cartridge, hardwarebook.info](https://www.hardwarebook.info/Mega_Drive_Cartridge) (última edição da página: 2010-03-01; cita phm.lu e gamesx.com, **não lidos**). Conferido pino a pino contra a tabela acima: **os 64 pinos físicos concordam** (A1 a A32 e B1 a B32; A1 = GND, A2 = +5V, A31 = +5V, B1 = áudio esquerdo, B32 = `CART_IN`).

Nomes que a HwB usa e que diferem das outras fontes (mesmo pino físico):

| Pino | HwB | Descrição da HwB | Leitura |
|---|---|---|---|
| B1 / B3 | `laudio` / `raudio` | áudio (entrada do console) | = SL1 / SR1 |
| B2 | `H_RESET` | `?` | = `/MRES` |
| B12 | `VIDEO` | `?` | = `/YS` |
| B15 | `HS_CLK` | `?` | = `EDCLK` |
| B16 | `C_OE` | "Chip Output Enable" | = `/CAS0`, `/OE` (**agora 4 fontes: é o `/OE` da ROM**) |
| B17 | `C_CE` | `?` | = `/CE0` |
| B19 | `CLK` | "Clock" | = `VCLK` |
| B21 | `?` | `?` | = `/CAS2` |
| B26 | `LO_MEM` | `?` | **= `/ASEL` / `/CE_HI`: três nomes diferentes; `LO_MEM` (memória baixa) e `CE_HI` soam opostos. Significado continua PENDENTE** |
| B27 | `RESET` | "Reset" | = `/VRES` |
| B28 | `LDSW` | "even words of SRAM" | = `/LWR`. A descrição da HwB fala em "even words"; **não usar para decidir a polaridade do byte** |
| B29 | `UDSW` | "odd words of SRAM" | = `/UWR` |
| B30 | `S_RESET` | `?` | **Open-ED/oscr: `/M3`, `SMS_MODE`. Nome diferente, PENDENTE** |
| B31 | `?` | "phantom address line" | = `/TIME` |
| B32 | `CART_IN` | `?` | = `/CART` (GND no cartucho) |

Só `C_OE` (B16) e a tabela de endereços e dados ganharam confirmação nova. **Nenhum significado de `/ASEL`, `/CE0`, `/CAS2`, `/TIME`, `/DTACK` foi definido** pela HwB.

Fontes que não pude ler: Sega Retro (bloqueio anti-bot, antes), ConsoleMods (`consolemods.org/wiki/Genesis:Connector_Pinouts`, HTTP 403 em 2026-11-22). Uma busca resumiu a ConsoleMods com `B16 CAS0`, `B17 CE_0`, `B20 DTACK`, `B21 CAS2`, `B31 TIME`, `B32 CART`, o que coincide com o `oscr_minimal`; é resumo de busca, **não lido por nós**.

## Efeito no MD-2 (sem save)

O MD-2 só usa: A1 a A21, D0 a D15, `/CE0` (B17), `/CAS0` = `/OE` (B16), `/LWR` (B28), `/UWR` (B29), `/CART` (B32) e +5V/GND. Todos concordam em nome e pino nas fontes que os listam. Os pinos PENDENTES (`/ASEL`, `/TIME`, `/CAS2`, `/M3`, `/DTACK`) **não entram no MD-2**; entram só no MD-2 com save e no MD-8 (`$A130F1`, SSF2).
