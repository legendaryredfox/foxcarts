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

## Decisão (D25)

Usar o **mesmo perfil lateral e a mesma aba da EWROM, com o corpo reduzido a 49,6 mm de altura** (altura do corpo da placa CNROM): fica 100,0 × 64,1 mm, **dentro do limite de 100 × 100 mm do pedido mais barato da JLCPCB** (a EWROM inteira, 100 × 110, passaria desse limite). Sem os dois furos da parte alta.

Contorno proposto (coordenadas do arquivo da EWROM, topo em y = 77,4):

```
(77,0; 77,4) → (177,0; 77,4) → (177,0; 99,0) → (172,0; 99,0) → (172,0; 101,5) → (175,5; 101,5) → (175,5; 107,5) →
(177,0; 107,5) → (177,0; 127,0) → (173,75; 127,0) → (173,75; 141,5) → (80,25; 141,5) → (80,25; 127,0) → (77,0; 127,0) →
(77,0; 110,0) → (78,5; 110,0) → (78,5; 104,0) → (82,0; 104,0) → (82,0; 101,5) → (77,0; 101,5) → (77,0; 77,4)
```

**PENDENTE (usuário, com um cartucho NES real):** conferir comprimento do corpo, largura da aba, posição dos recortes e espessura da PCB (1,2 mm segundo o `nes-cnrom` e o arquivo da EWROM; D-N3). Se o corpo curto não servir na carcaça, voltar ao corpo inteiro da EWROM.
