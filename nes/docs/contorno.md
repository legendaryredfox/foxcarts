# Contorno da PCB NES

Estado: **rascunho de 2026-11-21.** Medidas de `Gumball2415/NES-Famicom-Cartridge-Dimensions`, placa `NES-EWROM-01` (TAPR OHL v1.0, Copyright 2007 TAPR, http://www.tapr.org/OHL), `Edge.Cuts` do arquivo `NES-EWROM-01.kicad_pcb`. Coordenadas absolutas do arquivo, mm, y para baixo. **Não medido por nós** num cartucho real.

## O que a placa medida (EWROM) tem

- Corpo: x 77,0–177,0 (**100,0 mm**), y 31,5–127,0 (95,5 mm). Aba dos contatos: x 80,25–173,75 (**93,5 mm**), y 127,0–141,5 (**14,5 mm**). Total 100,0 × 110,0 mm.
- Recortes laterais perto da aba, a 17,0–25,5 mm acima da base da aba:
  - esquerda: (77,0; 101,5)→(82,0; 101,5)→(82,0; 104,0)→(78,5; 104,0)→(78,5; 110,0)→(77,0; 110,0);
  - direita: (177,0; 99,0)→(172,0; 99,0)→(172,0; 101,5)→(175,5; 101,5)→(175,5; 107,5)→(177,0; 107,5).
- Dois furos desenhados em `Edge.Cuts` na parte alta (centro (127; 73,5) r 2,5 e (132,5; 64) r 1,5), que são da placa maior (MMC5) e ficam além do corpo curto abaixo.
- Contatos: ver `_lib/foxcarts.pretty/NES_Edge_72.kicad_mod` (origem no centro da aba, x = 127,0; base da aba em y = 127,0; borda de inserção em y = 141,5).

## Outra placa de referência (afirmação do autor, não medida por nós)

`emeargt/nes-cnrom` (NES-CN-ROM-256-05): 99,7 × 63,9 mm no total, corpo de 49,6 mm de altura, aba de 93,5 × 14,3 mm, com recortes laterais na mesma posição relativa à base da aba (17,1–25,7 mm acima dela). O README dele diz que as dimensões batem com o original e que serve em carcaças padrão e de reprodução.

## Decisão (D25, revisada em 2026-11-21)

Perfil lateral e aba da EWROM (medidas TAPR OHL), com o **corpo alongado para 63,6 mm** de altura (y 63,4 a 127,0): **100,0 × 78,1 mm** no total, dentro do limite de 100 × 100 mm do pedido mais barato da JLCPCB e abaixo dos 110 mm da EWROM inteira, que se sabe caber na carcaça (medida pelo autor do repositório). Sem os dois furos da parte alta.

A primeira proposta era um corpo de 49,6 mm (altura do corpo da CNROM do `nes-cnrom`, afirmação do autor). Não deu para rotear nessa altura: os 57 sinais dos fingers precisam de um canal de ~13 mm entre a flash/SRAM e a aba. O usuário autorizou crescer em y desde que caiba na carcaça (2026-11-21).

Contorno (coordenadas do arquivo da EWROM; só o topo mudou):

```
(77,0; 63,4) → (177,0; 63,4) → (177,0; 99,0) → (172,0; 99,0) → (172,0; 101,5) → (175,5; 101,5) → (175,5; 107,5) →
(177,0; 107,5) → (177,0; 127,0) → (173,75; 127,0) → (173,75; 141,5) → (80,25; 141,5) → (80,25; 127,0) → (77,0; 127,0) →
(77,0; 110,0) → (78,5; 110,0) → (78,5; 104,0) → (82,0; 104,0) → (82,0; 101,5) → (77,0; 101,5) → (77,0; 63,4)
```

**PENDENTE (usuário, com um cartucho NES real):** conferir se o comprimento do corpo (63,6 mm) cabe na carcaça, a largura da aba, a posição dos recortes e a espessura da PCB (1,2 mm, D-N3).
