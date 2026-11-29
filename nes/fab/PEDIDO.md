# Pedido JLCPCB, foxcarts NES v1.1 (flash em PLCC-32, D33)

Estado: **gerbers gerados em 2026-11-21, NÃO enviados.** Nada vai para a JLCPCB sem o usuário aprovar (fase 6 ⏸, CLAUDE.md seção 0).

Arquivos: `gerbers-v1.1/` e `foxcart-v1.1-gerbers.zip` (gerbers + `foxcart.drl`; sem `.gbrjob` nem mapa de furos), gerados com `kicad-cli` 10.0.8 a partir de `nes/hardware-v1.0/foxcart.kicad_pcb`. Estado na geração: DRC 0 violações, 0 ligações abertas, paridade com o esquemático 0; `tools/check_netlist.py --board nes` OK.

| Campo | Valor |
|---|---|
| Camadas | 2 |
| Dimensões | **100,0 × 78,1 mm** (D25; dentro do limite de 100 × 100 mm do pedido mais barato) |
| Quantidade | 5 |
| Espessura | **1,2 mm** (nesdev, medida com paquímetro, ±0,05 mm; D28). Repros do usuário medem ≈1,5 mm; **decisão do usuário: manter 1,2 mm** |
| Acabamento | HASL sem chumbo (D20) |
| Máscara | Verde (D20) |
| Chanfro / dedos dourados | **Decidido (D45, 2026-11-28): chanfro pago na JLCPCB, 30°, com HASL sem chumbo (sem ENIG).** Na tela: marcar "Gold Fingers: Yes" (é a opção que libera o chanfro) e escolher 30°. Pela ajuda da JLCPCB, com HASL os dedos saem estanhados, não dourados. **Não confirmado** que a tela aceita "Gold Fingers" com HASL: se não aceitar, voltar a falar com o usuário (opções: HASL + chanfro lixado em casa, ou ENIG). Placa 100 × 78,1 mm passa do mínimo de 50 mm por lado; área do chanfro sem cobre (pads terminam 1,0 mm antes da borda de inserção) |

## Pendências antes de pedir

0. **Passo do slot de 72 pinos do Turbo Game** (D29): se for 2,54 mm em vez de 2,50 mm, os fingers das pontas ficam deslocados; medir antes de pedir (`docs/referencia/conectores-clones.md`).
1. **Medir um cartucho NES real**: comprimento do corpo (63,6 mm), largura da aba (93,5 mm), recortes laterais e espessura. O corpo foi alongado em relação ao CNROM (D25).
2. **Janela de máscara dos fingers**: o desenho do repositório de medidas expõe 5,5 mm de cobre na face da etiqueta e 10 mm na traseira (vem da `NES-EWROM-01`); conferir num cartucho real.
3. ~~Aprovar `nes/docs/pinmap.md` e `nes/docs/cic.md`~~: **aprovados em 2026-11-28 (D44).**
4. Decidir o CIC (D-N1: soquete DIP-16 e/ou ATtiny13A em soquete; só um montado por vez) e conseguir o chip/firmware.
5. Abrir o zip num visualizador de gerbers independente (não havia `gerbv` aqui).
