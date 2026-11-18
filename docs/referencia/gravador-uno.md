# Gravador de flash com Arduino Uno (SST39SF040)

Estado: **plano**, nada montado nem testado (2026-11-18). Serve para gravar a flash do cartucho enquanto o usuário não tem a placa `oscr_minimal/boards/famicom` nem um TL866/T48.

## Por que é possível

- A SST39SF040 (512 KB, DIP-32, alimentação de 5 V) precisa de 19 linhas de endereço, 8 de dados e 3 de controle (`/CE`, `/OE`, `/WE`). O Uno só tem ~20 pinos, então o endereço passa por **registradores de deslocamento 74HC595**.
- O projeto **TommyPROM** (TomNisbet, Arduino Uno/Nano) já faz isso e **suporta SST39SF040**: A0–A15 pelos 2× 74HC595, A16–A18 direto em D10–D12. Fonte: [repositório](https://git.applefritter.com/Apple-2-HW/TommyPROM) e [intro](https://git.applefritter.com/Apple-2-HW/TommyPROM/src/branch/master/docs/_docs/00-intro.md). A documentação do driver SST39SF menciona um pino VPP de 12 V; o SST39SF040 é uma peça de 5 V única e **o datasheet deve ser conferido antes de ligar qualquer 12 V**. A fonte de 13 V do usuário (para o PIC) **não** deve ser ligada a este circuito sem essa conferência.
- Circuito sugerido, THT: Uno, 2× 74HC595 (DIP-16), soquete ZIF ou torneado DIP-32, 3 capacitores de 100 nF, resistor de pull-up em `/WE` e `/CE` (a conferir). Pode ser montado em protoboard ou placa perfurada, ou virar um shield de Uno (o `oscr_minimal/tools/pic/shield_uno/` é referência de como o usuário já fez isso).

## Verificação pendente (antes de montar)

1. Baixar o TommyPROM em `vendor/` (só leitura) e ler `docs/_docs/design-100-hardware.md` e o driver da SST39SF.
2. Conferir o datasheet da SST39SF040: tensão, tempos (programação de byte 14 µs, apagamento de setor 18 ms), sequência de comandos.
3. Conferir a licença do TommyPROM (para decidir como redistribuir).
4. Confirmar o pinout do soquete DIP-32 contra o datasheet.
5. Medir o tempo de gravação real: estimativa de ~1 minuto para 512 KB (a medir).

## Alternativas, em ordem

1. **TommyPROM em Uno** (esta nota).
2. **Gravar pelo cartucho no slot do `oscr_minimal/boards/famicom`** quando o usuário encomendar a placa (aproveita `WRITE_ROM`, mas o gravador nunca rodou em hardware).
3. Arduino Mega com shield genérico do `oscr_minimal` (modo "programador de flash genérico", sistema 7, só adaptador de flash do SNES/PLCC32): não serve diretamente para DIP-32 da SST39SF040; só por adaptador.
