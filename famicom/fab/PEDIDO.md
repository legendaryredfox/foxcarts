# Pedido JLCPCB, foxcarts Famicom v1.1 (flash em PLCC-32, D33)

Estado: **preparado em 2026-11-21, NÃO enviado.** **Vai no mesmo pedido da JLCPCB que o shield `oscr_minimal/boards/famicom_nes` v1.0** (D50; 117,1 × 79,1 mm desde o D51); o shield tem pedido próprio no `oscr_minimal` (`boards/famicom_nes/fab/PEDIDO.md`) e não é editado daqui. Nada vai para a JLCPCB sem o usuário aprovar (fase 6 ⏸, CLAUDE.md seção 0).

Arquivos: `gerbers-v1.1/` (gerbers + `foxcart.drl`) e `foxcart-v1.1-gerbers.zip` (o que se envia; sem `.gbrjob` nem o mapa de furos). Gerados com `kicad-cli` 10.0.8 a partir de `hardware-v1.0/foxcart.kicad_pcb`. Estado do projeto na geração: DRC 0 violações, 0 ligações abertas; ERC 0; `tools/check_netlist.py` OK.

## Parâmetros do pedido

| Campo | Valor |
|---|---|
| Camadas | 2 |
| Dimensões | 90,0 × 56,8 mm (contorno com aba, ver `docs/contorno.md`) |
| Quantidade | 5 |
| Espessura | **1,2 mm** (nesdev, medida com paquímetro, ±0,05 mm; D28) |
| Acabamento | HASL sem chumbo |
| Cobre | Padrão da JLCPCB (**PENDENTE** conferir na tela de pedido; o projeto assume o peso padrão) |
| Cor da máscara | **Verde** (decidido pelo agente por delegação do usuário, 2026-11-21: é a cor padrão da JLCPCB, sem acréscimo; o render 3D já usa verde) |
| Dedos dourados / chanfro | **Decidido (D46, 2026-11-28): chanfro pago de 30° com HASL sem chumbo, sem ENIG, SÓ SE a diferença de preço for de até US$ 2,50** em relação ao mesmo pedido sem chanfro. Na tela: marcar "Gold Fingers: Yes" (libera o chanfro), escolher 30°, manter HASL e comparar o total com e sem a opção. Diferença acima de US$ 2,50, ou tela que não aceite "Gold Fingers" com HASL: **não marcar** e lixar o chanfro em casa (regra anterior, D20). Com HASL os dedos saem estanhados (ajuda da JLCPCB). Placa 90,0 × 56,8 mm passa do mínimo de 50 mm; área do chanfro sem cobre (pads terminam 1,0 mm antes da borda) |
| Número do pedido na placa | Aceitar o código padrão da JLCPCB (D20); se cair sobre texto, é só estético. Conferir na tela de pedido |

## Avisos ao usuário

1. **Chanfro + HASL.** A build guide do `emeargt/nes-cnrom` (placa de cartucho NES encomendada na JLCPCB) usa **ENIG + "gold fingers com chanfro de 45°" + 1,2 mm**, o que indica que o chanfro é oferecido junto com o ouro; com HASL **não confirmado**. Com HASL sem chumbo (decisão atual, CLAUDE.md seção 1) ele pode não estar disponível. Opções: (a) pedir HASL sem chanfro e chanfrar a borda com lixa fina em casa (a placa de 1,2 mm entra no slot sem o chanfro, mas o encaixe é mais duro); (b) trocar para ENIG e pagar o acréscimo. **Decisão do usuário.** Confirmar na tela de pedido atual; as opções mudam.
2. **Desgaste.** HASL sem chumbo desgasta rápido em contatos inseridos muitas vezes. Para uso frequente, ENIG é melhor.
3. **Espessura.** 1,2 mm confirmado na nesdev (página "Famicom cartridge dimensions", ±0,05 mm, paquímetro; D28). O usuário só tem cópias (repros), que deram ≈1,5 mm no paquímetro (placa de 1,6 mm típica de repro); **decisão do usuário: manter 1,2 mm** (D28). Não há tolerância publicada do conector do console.
4. **Recortes do contorno** (entalhes laterais e rasgo interno): mantidos, ver D19. O usuário corrigiu uma remoção anterior; a carcaça usa esses pontos.
5. **Visualizador independente: FEITO em 2026-11-28** com `gerbonara` 1.5.0 (biblioteca Python independente do KiCad, instalada só no scratchpad). O zip abre com as 7 camadas (F/B cobre, máscara, serigrafia e `Edge_Cuts`) e a furação; contorno 90,0 × 56,8 mm; cobre a ≥ 0,55 mm das bordas laterais e de cima e a 1,05 mm da borda de inserção; máscara aberta sobre os 60 fingers até a borda; serigrafia dentro da placa; furos: 136 × 0,8 mm (componentes), 73 × 0,3 mm e 1 × 0,4 mm (vias). Nada errado encontrado. Antes de pagar, ainda vale olhar a prévia da própria JLCPCB.

## Conferido nos arquivos gerados

- Camadas: `F.Cu`, `B.Cu`, máscaras, serigrafias, `Edge.Cuts`.
- Furação: 3 diâmetros, 0,30 mm (73 vias), 0,40 mm (1 via) e 0,80 mm (furos de componente, todos PTH), em `foxcart.drl` (Excellon, mm, origem absoluta). Revisão de 2026-11-22: o texto anterior dizia 2 diâmetros.
- Fingers: máscara aberta (`--subtract-soldermask`), sem solda de máscara por cima.
