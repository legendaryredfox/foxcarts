# CIC no cartucho NES (decisão D-N1: soquete DIP-16 original **e** clone em ATtiny13)

Estado: **ligações aprovadas pelo usuário em 2026-11-28 (D44); nada montado nem testado.** Fontes:

- **n**: nesdev, [CIC lockout chip](https://www.nesdev.org/wiki/CIC_lockout_chip) e [pinout](https://www.nesdev.org/wiki/CIC_lockout_chip_pinout). Extraído por um subagente (resumo, não literal): **conferir as páginas ao revisar**.
- **c**: `emeargt/nes-cnrom` (CC BY-SA 4.0), netlist `NES-CN-ROM-256-05.net`: `U1` = "CIC 6113" (DIP-16) e `U3` = ATtiny13A-PU (DIP-8), **ligados em paralelo nas mesmas redes**, com um dos dois montado por vez (a build guide dele usa o clone AVR).

## Ligações (as duas fontes concordam)

Cartucho = lado "key" do par lock/key.

| pino do conector | rede | CIC DIP-16 (original) | ATtiny13A (clone, krikzz) |
|---|---|---|---|
| 35 | CIC toMB | 1 (Data Out) | 5 (dout) |
| 34 | CIC toPak | 2 (Data In) | 6 (din) |
| 71 | CIC CLK | 6 (Clk in) | 2 (clk) |
| 70 | CIC +RST | 7 (Reset) | 7 (rst) |
| 36 | +5V | 16 | 8 |
| 1 / 72 | GND | 3, 4 (Lock/Key = GND na cartucho), 8, 11, 12, 13, 14, 15 | 4 |

Demais pinos do ATtiny13A: 1 sem ligação, 3 = LED de status (baixo com o bloqueio funcionando; opcional, **não usar na placa sem decidir**). Pino 5 do DIP-16 sem ligação.

Pinos 11–15 do DIP-16 vão a GND no cartucho (nesdev: GND em ambos os CICs do NES; só multi-jogo os usa para endereçar vários). Pino 4 em GND é o que faz o chip agir como "key".

## Variantes do CIC original (nesdev, cartuchos de 72 pinos)

3193 e 6113 NTSC; 3197 PAL-A; 3195 PAL-B; 3196 Ásia. O CIC do cartucho precisa ser compatível com a região do console. O clone de krikzz é "multirregião" (segundo a build guide do nes-cnrom e a nesdev), **conferir no repositório dele**.

## O que não foi confirmado

- A fonte de clock do CIC do cartucho: nos dois CICs o clock vem do conector (pino 71), compartilhado com o CIC do console. Confirmar no esquema do nes-cnrom, que liga ambos os chips ao pino 71.
- Como programar o ATtiny13A: o autor do nes-cnrom usa um Arduino Uno como programador ISP com `avrdude` (o usuário tem Uno e Mega). Fusíveis e arquivo `.hex`: do repositório `krikzz/avrciczz`; **licença não conferida**. Este repositório **não redistribui** o firmware (D-N1).
- Placas com bomba de carga/-5 V (Camerica, Color Dreams etc.) congelam o CIC; não se aplica a este projeto, que não tem isso.
- Ligação opcional dos chips: um só montado por vez. Não ligar os dois simultaneamente (dois drivers nas linhas 34/35).

## Atenção de licença

`nes-cnrom` é CC BY-SA 4.0. Este projeto usa CC BY-NC-SA 4.0 para hardware (CLAUDE.md seção 1), que **não é compatível** com derivar uma obra BY-SA. Por isso: **não copiar** esquemático nem layout dele, só usar como fonte de fatos (qual pino liga em qual) e **redesenhar** do zero.
