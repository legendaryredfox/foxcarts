# Esquema, foxcarts Mega Drive (esqueleto)

A preencher na fase M2 (blocos) e M4 (esquemático). Ver `spec.md` seção 3 e `plan.md`.

Previsto para o MD-2 sem save: conector de 64 pinos (`MD_Edge_64`, a criar em `_lib/`), 4× SST39SF040 em soquete PLCC-32 THT (dois pares de 8 bits; D33), seleção do par, `/CART` ao GND, 100 nF por CI. Variante com save: SRAM 62256 SOP-28 + CR2032 (footprint também aceita FRAM), `$A130F1`, `/CAS2`.

**PENDENTE:** significado de `/CE0`, `/CAS0`, `/CAS2`, `/TIME`, `/ASEL` (fase M1).
