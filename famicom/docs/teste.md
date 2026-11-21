# Teste, foxcarts Famicom v1.0

Rascunho (fase 7). Quem executa os testes com hardware real é o usuário; **registre os resultados em `docs/historico/`** (data, o que foi medido, fotos se houver). Fonte da pinagem: `famicom/docs/pinmap.md`.

## Parte 1: sem energia, sem CIs nos soquetes

1. **Curto 5 V–GND:** multímetro em continuidade entre o pino 30 e o pino 1 do conector (conferir no `pinmap.md` quais são +5V e GND; **PENDENTE** cruzar o pino 31 com a medição de cartucho real, D-P1). Esperado: aberto. Se apitar, procure ponte de solda nos soquetes.
2. **Fingers → soquetes:** para cada sinal do `pinmap.md`, continuidade do finger ao pino do soquete correspondente (flash, SRAM, 74HCT). Esperado: conforme o esquemático; `tools/check_netlist.py` já cobre isto no projeto, aqui se verifica a placa montada.
3. **VCC/GND dos soquetes:** cada soquete tem +5V e GND nos pinos certos (datasheet de cada CI) e o capacitor correspondente entre eles.
4. **Jumpers:** conferir que estão como o esquema exige e que nenhum pad ficou em ponte sem querer.

## Parte 2: CIs no soquete, sem console

1. Coloque os CIs, pino 1 alinhado.
2. Cartucho no slot do `oscr_minimal/boards/famicom` (ainda **não encomendado** pelo usuário, 2026-11-18) ou no gravador Uno (`docs/referencia/gravador-uno.md`).
3. `INFO` e `DETECT` do NES no firmware do OSCR. Esperado: `flashid == 0xBFB7`, mensagem "NESmaker Flash Found".
4. Se falhar, **isole antes de culpar um lado**: o gravador do OSCR nunca rodou em hardware (`oscr_minimal/docs/referencia/funcoes-oscr.md`), e o risco D-P4 (`NESmaker_ID` lê com A14=1) também pode causar falha de `DETECT`.

## Parte 3: gravação

1. `WRITE_ROM` de uma ROM pequena de teste (NROM-like convertida para o layout do mapper 30).
2. `DUMP_ROM` e comparação do CRC32.

## Parte 4: console

1. Cartucho no Famicom (ou NES por adaptador 60→72). A ROM de teste deve executar.
2. Falhas típicas a investigar, na ordem: contato dos fingers (limpar), 5 V presente nos CIs, banco certo (último banco fixo em `$C000`), CHR-RAM sendo escrita pelo jogo.
