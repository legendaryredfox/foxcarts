# `_lib/`: footprints compartilhados

Biblioteca `foxcarts.pretty` (KiCad 10).

| footprint | origem | licença |
|---|---|---|
| `Famicom_Edge_60` | Gerado por `tools/gen_edge_footprint.py`. Medidas dos 60 contatos e da janela de máscara recriadas a partir de `Gumball2415/NES-Famicom-Cartridge-Dimensions`, placa `HVC-CNROM-256K-01` (medida em cartucho real, ±0,05 mm) | TAPR OHL v1.0, Copyright 2007 TAPR (http://www.tapr.org/OHL). Aviso mantido aqui e no script |
| `DIP-14/16/20_W7.62mm_Socket`, `DIP-28_W7.62mm_Socket`, `DIP-28_W15.24mm_Socket`, `DIP-32_W15.24mm_Socket` | Cópia da biblioteca oficial do KiCad (`Package_DIP`) | CC-BY-SA 4.0 com exceção de footprints do KiCad |
| `C_Disc_D5.0mm_W2.5mm_P5.00mm` | Biblioteca oficial do KiCad (`Capacitor_THT`) | idem |
| `SolderJumper-2/3_P1.3mm_Open_Pad1.0x1.5mm` | Biblioteca oficial do KiCad (`Jumper`) | idem |

Conferido (2026-11-18): os 60 pads do `Famicom_Edge_60` batem em posição, tamanho e camada com o footprint de origem.

## Pads de alimentação (do footprint medido)

- Face F.Cu (pinos 1–30): pino 1 e pino 30 com 2,6 × 6,7 mm; pino 16 com 1,6 × 6,7 mm (mais longo, **GND**); demais 1,6 × 5,7 mm.
- Face B.Cu (pinos 31–60): pino 31 com 2,6 × 6,7 mm; demais 1,6 × 5,7 mm.
- **Atenção:** no footprint medido o pino 31 é largo, a face de trás começa em x = −37,33 e o pino 60 fica em x = 36,83. Isso bate com a ordem do `pinmap.md`, mas o desenho do pino 31 largo reforça que ele é alimentação (D-P1). Conferir num cartucho real.
- Os footprints DIP são os de **soquete** (pads de 1,6 mm, furo 0,8 mm), anel de 0,4 mm, acima do mínimo de 0,25 mm do projeto.

## Pendente

- Footprint da SRAM sem soquete (62256 de 600 mil ou 300 mil): decidir com a altura da carcaça (fase 5).
- Furos de fixação da carcaça: o arquivo de origem só os desenha como comentário (`Cmts.User`, círculos em (0, −10,3) r = 2,5 e em (−5,5, −19,8) r = 1,5, y relativo à aba). Não os trato como furos reais até o usuário medir.
