# Contorno da PCB (da placa medida `HVC-CNROM-256K-01`)

Fonte: `Edge.Cuts` de `vendor/NES-Famicom-Cartridge-Dimensions/HVC-CNROM-256K-01/HVC-CNROM-256K-01.kicad_pcb` (TAPR OHL v1.0). Coordenadas absolutas do arquivo, mm, y para baixo.

- Corpo: x 82,0–172,0 (90,0), y 80,9–127,0 (46,1).
- Aba dos contatos: x 87,8–166,2 (78,4), y 127,0–137,7 (10,7). Ombros de 5,8 mm.
- Sem entalhes nem rasgo interno: a placa medida os tinha (y 101,8–103,8), mas a carcaça real não os usa (confirmado pelo usuário em 2026-11-21, D19), então foram removidos.
- Total: 90,0 × 56,8 mm.

Uso na fase 5: contorno em `Edge.Cuts`; footprint `Famicom_Edge_60` com origem em (127, 127) (centro da aba em x = 127,0; início da aba em y = 127,0, com a borda de inserção em y = 137,7). Chanfro do pedido: ver `famicom/fab/PEDIDO.md` (fase 6).
