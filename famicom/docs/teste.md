# Teste, foxcarts Famicom v1.0

Rascunho (fase 7). Quem executa os testes com hardware real é o usuário; **registre os resultados em `docs/historico/`** (data, o que foi medido, fotos se houver). Fonte da pinagem: `famicom/docs/pinmap.md`.

## Parte 1: sem energia, sem CIs nos soquetes

1. **Curto 5 V–GND:** multímetro em continuidade entre o pino 30 e o pino 1 do conector (conferir no `pinmap.md` quais são +5V e GND; **PENDENTE** cruzar o pino 31 com a medição de cartucho real, D-P1). Esperado: aberto. Se apitar, procure ponte de solda nos soquetes.
2. **Fingers → soquetes:** para cada sinal do `pinmap.md`, continuidade do finger ao pino do soquete correspondente (flash, SRAM, 74HCT). Esperado: conforme o esquemático; `tools/check_netlist.py` já cobre isto no projeto, aqui se verifica a placa montada.
3. **VCC/GND dos soquetes:** cada soquete tem +5V e GND nos pinos certos (datasheet de cada CI) e o capacitor correspondente entre eles.
4. **Jumpers:** conferir que estão como o esquema exige e que nenhum pad ficou em ponte sem querer.

## Parte 2: CIs no soquete, sem console

1. Coloque os CIs, pino 1 alinhado.
2. Cartucho no slot do `oscr_minimal/boards/famicom` (o gravador do projeto, D22; ainda **não encomendado** pelo usuário). O roteiro de bancada do lado do gravador é `oscr_minimal/docs/referencia/teste-de-bancada.md`, seção "Gravação em flash de NES (cartucho foxcarts, mapper 30)": use os passos de lá para ID, 16 KB, leitura de volta, 512 KB (`--fill-kb 512`) e console. Antes, valide a leitura (`dump`) do gravador com um cartucho comum.
3. `INFO` e `DETECT` do NES no firmware do OSCR. Esperado: `flashid == 0xBFB7`, mensagem "NESmaker Flash Found".
4. Se falhar, **isole antes de culpar um lado**: o gravador do OSCR nunca rodou em hardware (`oscr_minimal/docs/referencia/funcoes-oscr.md`), e o risco D-P4 (`NESmaker_ID` lê com A14=1) também pode causar falha de `DETECT` (mitigado: o firmware tenta de novo com banco 0, `oscr_minimal` D194).

## Parte 3: gravação

1. `WRITE_ROM` de uma ROM pequena de teste (NROM-like convertida para o layout do mapper 30).
2. `DUMP_ROM` e comparação do CRC32.

## Parte 4: console

1. Cartucho no Famicom ou no slot de 60 pinos do Turbo Game CCE do usuário (o console tem os dois slots, D-N4; NES por adaptador 60→72 também serve). A ROM de teste deve executar.
2. Falhas típicas a investigar, na ordem: contato dos fingers (limpar), 5 V presente nos CIs, banco certo (último banco fixo em `$C000`), CHR-RAM sendo escrita pelo jogo.
