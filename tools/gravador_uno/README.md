# Gravador de flash com Arduino Uno (guia de protoboard / placa perfurada)

> **ARQUIVADO (2026-11-21):** o gravador do projeto é o `oscr_minimal` (D22). Este guia é só uma reserva e não será desenvolvido (sem shield KiCad).

Estado: **rascunho de 2026-11-21, nada montado nem testado.** Mapa de ligações extraído do código do TommyPROM (commit `37189532`, clone local em `vendor/TommyPROM`, só leitura): `Configure.h`, `PromAddressDriver.cpp`, `PromDevice.cpp`, `PromDeviceSST39SF.cpp` e `docs/_docs/design-100-hardware.md`. Contexto e riscos: `docs/referencia/gravador-uno.md`.

Serve para gravar a flash **SST39SF040** (DIP-32) do cartucho foxcarts fora do cartucho, enquanto a placa `oscr_minimal/boards/famicom` não existe. Alimentação **só 5 V, vinda do Uno**. **Não ligue a fonte de 13 V a este circuito.**

## Peças (todas THT)

| Qtd | Peça | Observação |
|---|---|---|
| 1 | Arduino Uno | |
| 2 | 74HC595 (DIP-16) | Registradores de deslocamento do endereço |
| 1 | Soquete DIP-32 600 mil, de preferência ZIF | A flash vai aqui. A flash do cartucho (U1) também é DIP-32 600 mil |
| 3 | Resistor 10 kΩ | Pull-up de `/WE`, `/CE`, `/OE` (ver abaixo; valor a conferir) |
| 3 | Capacitor cerâmico 100 nF | Um em cada 74HC595 e um junto ao soquete |
| — | Protoboard grande ou placa perfurada, fios | |

## Ligações

### Controle e dados (Uno → flash)

| Uno | Flash (pino DIP-32) | Sinal |
|---|---|---|
| A0 | 31 | `/WE` (ativo em 0) |
| A1 | 22 | `/CE` (ativo em 0) |
| A2 | 24 | `/OE` (ativo em 0) |
| D2 | 13 | D0 |
| D3 | 14 | D1 |
| D4 | 15 | D2 |
| D5 | 17 | D3 |
| D6 | 18 | D4 |
| D7 | 19 | D5 |
| D8 | 20 | D6 |
| D9 | 21 | D7 |
| D10 | 2 | A16 |
| D11 | 30 | A17 |
| D12 | 1 | A18 |

O código põe A16, A17 e A18 em D10, D11 e D12 (`PORTB = (PORTB & ~0x1c) | ((addr << 2) & 0x1c)` em `PromAddressDriver.cpp`).

### Registradores 74HC595 (endereço A0–A15)

O código usa dois 595 que recebem o **mesmo** dado serial (A5) e têm clocks de deslocamento **separados**; o RCLK é comum (D13). Não há encadeamento (QH' não é usado). `LSR` = registrador baixo (A0–A7), `USR` = alto (A8–A15). Cada byte é enviado com o MSB primeiro, então QA = bit 0 e QH = bit 7.

| Uno | 595 LSR | 595 USR |
|---|---|---|
| A3 | | pino 11 (SRCLK) |
| A4 | pino 11 (SRCLK) | |
| A5 | pino 14 (SER) | pino 14 (SER) |
| D13 | pino 12 (RCLK) | pino 12 (RCLK) |
| +5 V | pinos 16 (VCC) e 10 (SRCLR) | pinos 16 (VCC) e 10 (SRCLR) |
| GND | pinos 8 (GND) e 13 (OE) | pinos 8 (GND) e 13 (OE) |

Saídas dos 595 para a flash (pinagem padrão do 74HC595: QA=15, QB=1, QC=2, QD=3, QE=4, QF=5, QG=6, QH=7):

| Sinal | 595 | Pino do 595 | Pino da flash |
|---|---|---|---|
| A0 | LSR QA | 15 | 12 |
| A1 | LSR QB | 1 | 11 |
| A2 | LSR QC | 2 | 10 |
| A3 | LSR QD | 3 | 9 |
| A4 | LSR QE | 4 | 8 |
| A5 | LSR QF | 5 | 7 |
| A6 | LSR QG | 6 | 6 |
| A7 | LSR QH | 7 | 5 |
| A8 | USR QA | 15 | 27 |
| A9 | USR QB | 1 | 26 |
| A10 | USR QC | 2 | 23 |
| A11 | USR QD | 3 | 25 |
| A12 | USR QE | 4 | 4 |
| A13 | USR QF | 5 | 28 |
| A14 | USR QG | 6 | 29 |
| A15 | USR QH | 7 | 3 |

### Alimentação

| Ponto | Ligação |
|---|---|
| Flash pino 32 (VCC) | +5 V do Uno |
| Flash pino 16 (GND) | GND |
| Pull-ups 10 kΩ | de +5 V para `/WE` (pino 31), `/CE` (22) e `/OE` (24) da flash: evitam escrita espúria enquanto o Uno reinicia e os pinos flutuam. **Valor a conferir**; é só proteção, o firmware controla os três pinos |
| 100 nF | um por 595 (entre pinos 16 e 8) e um entre pinos 32 e 16 da flash, curtos |

A pinagem do DIP-32 acima vem do símbolo `Memory_Flash:SST39SF040` do KiCad (JEDEC; pino 31 chamado `PGM` no símbolo é o `/WE`). O datasheet disponível é de cópia de terceiro e não trazia o desenho do PDIP (`docs/referencia/flash-sst39sf040.md`): **PENDENTE conferir no datasheet oficial da Microchip antes de ligar a primeira flash.**

## Firmware

1. Baixe o TommyPROM do repositório oficial (`github.com/TomNisbet/TommyPROM`). **O clone local não tem arquivo de licença**; por isso este repositório não redistribui o código dele: baixe você mesmo.
2. Abra `TommyPROM/TommyPROM.ino` na Arduino IDE.
3. Em `Configure.h`, deixe **só** `#define PROM_IS_SST39SF` descomentado (comente `PROM_IS_28C`).
4. Placa Arduino Uno, compile, grave, abra o monitor serial na velocidade que o `TommyPROM.ino` indicar.
5. O driver apaga o setor de 4 KB automaticamente na primeira escrita nele (`PromDeviceSST39SF.cpp`). Gravação via XModem.

## Teste (sem o cartucho)

1. Sem flash no soquete: meça +5 V entre VCC e GND de cada 595 e do soquete. Esperado ≈ 5 V, sem curto.
2. Com a flash no soquete, comando de leitura do TommyPROM (vazio de fábrica: tudo `FF`). Se ler lixo estável, as linhas de endereço e de dados conferem; use `HardwareVerify` do repositório do TommyPROM para testar o endereço.
3. Grave um arquivo pequeno e leia de volta; compare. Meça o tempo para 512 KB: **a medir**.
4. Só depois use no cartucho (a flash do foxcarts é a mesma peça no soquete U1 e dá para trocá-la entre o gravador e o cartucho).

## Pendente

- Conferir o pinout DIP-32 e o ID `0xBFB7` no datasheet oficial.
- Confirmar a licença do TommyPROM.
- Versão em shield KiCad (decisão de 2026-11-18: entregar as duas formas) ainda não desenhada.
