# Esquema conceitual, foxcarts Mega Drive MD-2 sem save (rascunho, fase M2)

Rascunho de 2026-11-22. **Aguarda revisão do usuário (⏸ M2).** Base: `pinmap.md` (4 fontes concordam nos pinos usados), `spec.md`, D31 e D33. Nada foi testado; tempos e polaridade de byte são PENDENTES (seção 5).

## 1. Blocos

| Bloco | Peças | Função |
|---|---|---|
| Conector | `MD_Edge_64` (a criar, fase M3) | 64 dedos, 2,54 mm, PCB de 1,6 mm |
| Flash, byte baixo | U1 (par 0), U3 (par 1): SST39SF040-70-4C-NHE, PLCC-32 em soquete THT (D33) | ligadas a D0 a D7 |
| Flash, byte alto | U2 (par 0), U4 (par 1): idem | ligadas a D8 a D15 |
| Seleção de par | U5: 74HCT139 (DIP-16), metade A | `/CE0` + A20 + A21 → `/CE` dos pares |
| Desacoplamento | C1 a C5, 100 nF cerâmico THT | um por CI |
| Jumper de solda | JP1 | `/WE` do byte alto: `/UWR` (padrão) ou `/LWR` |

Capacidade: 4 × 512 KB = **2 MB** (par = 1 MB = 2 chips de 8 bits em paralelo). Total de CIs: 5 (4 flash + 1 lógica).

## 2. Ligações

Convenção: os pinos do SST39SF040 são os mesmos no PLCC-32 e no DIP-32 (D33; DS20005022F).

| Sinal da flash | Liga em | Observação |
|---|---|---|
| A0 a A18 (todas as 4 flash) | A1 a A19 do conector (A*n* do 68000 vira A*n*−1 do chip) | O 68000 não tem A0 no barramento de 16 bits; o chip enxerga endereço de palavra |
| DQ0 a DQ7, U1 e U3 | D0 a D7 | byte baixo |
| DQ0 a DQ7, U2 e U4 | D8 a D15 | byte alto |
| `/OE` (as 4) | `/CAS0` (B16, é o `/OE` da ROM; 4 fontes) | |
| `/CE`, U1 e U2 (par 0) | saída Y0 do U5 | $000000 a $0FFFFF |
| `/CE`, U3 e U4 (par 1) | saída Y1 do U5 | $100000 a $1FFFFF |
| `/WE`, U1 e U3 (byte baixo) | `/LWR` (B28) | |
| `/WE`, U2 e U4 (byte alto) | JP1: `/UWR` (B29) ou `/LWR` (B28) | ver 3 |
| VDD / VSS | +5V / GND | 100 nF junto de cada |
| U5 (74HCT139, metade A) | `/G` = `/CE0` (B17); A = A20; B = A21; Y0 → par 0; Y1 → par 1 | Y2/Y3 sem uso |
| U5, metade B | todas as entradas ao GND (`/G` ao +5V), saídas livres | evita entrada flutuando |
| `/CART` (B32) | GND | o console detecta o cartucho |
| `/VRES`, `/MRES`, `/ASEL`, `/TIME`, `/CAS2`, `/DTACK`, vídeo, áudio | **sem ligação** | não entram no MD-2 |

Por que decodificar A21: sem ele a ROM de 2 MB se repetiria em $200000 a $3FFFFF, faixa em que a variante com save põe a SRAM (`/CAS2`). Com A21 no U5 o MD-2 responde só de 0 a 2 MB.

## 3. Decisão sobre `/WE` (para o usuário)

O `md_rewriter` **não liga `/UWR`** (achado L2); o `oscr_minimal` liga os dois. Para os dois gravadores servirem:

- **JP1 em `/UWR` (padrão)**: cada byte é escrito pelo seu strobe, como no console.
- **JP1 em `/LWR`**: os 4 chips recebem o mesmo `/WE`; o gravador escreve o par junto com um strobe só. Serve ao `md_rewriter` sem mudar o hardware dele.

Custo zero (jumper de solda, regra do projeto). **Risco anotado:** `/WE` chega à flash também com o cartucho no console. Um jogo que escrevesse na faixa da ROM mandaria bytes para a flash; um comando só vale se completar a sequência `AAh`/`55h`/`A0h`, então o risco é baixo, mas **não está confirmado em hardware**. Alternativa: não ligar `/WE` e gravar por outro meio. Decisão do usuário.

## 4. BOM prevista (THT, fase M4 detalha)

| Ref | Peça | Qtd | Pacote |
|---|---|---|---|
| U1 a U4 | SST39SF040-70-4C-NHE | 4 | PLCC-32 em soquete PLCC-32 THT (**soquete ainda não escolhido; furo e altura PENDENTES**, ver `docs/continuacao.md`) |
| U5 | 74HCT139 | 1 | DIP-16, soquete opcional |
| C1 a C5 | 100 nF cerâmico | 5 | THT, passo 5 mm |
| JP1 | jumper de solda de 3 pads | 1 | footprint do projeto |

Área: 4 soquetes PLCC (≈ 19 × 24 mm cada) cabem na PCB de ≈ 83,5 mm × 66 mm (Open-ED); **não verificado** no layout.

## 5. PENDENTE

- Soquete PLCC-32 THT: escolha, diâmetro do pino e altura (a altura total tem que caber na carcaça do MD, ≈ 60 ou 66 mm; `medidas.md`).
- Dedo do conector (2,0 × 6,5 ou 1,52 × 6,0 mm).
- Tempo de acesso de ROM do 68000 contra flash de 70 ns e `74HCT139` (atraso ≈ 15 a 25 ns a 5 V no datasheet típico; **conferir o datasheet**, não usei valor de fonte).
- Polaridade de byte (`/LWR` = byte baixo = D0 a D7). Confirmei só pelo nome nas fontes; a HwB descreve `LDSW` como "even words" (ambíguo).
- Conversão de endereço de comando dos gravadores (`5555h`/`2AAAh` de palavra) e entrada de chip nos dois firmwares (`docs/referencia/megadrive-gravacao.md`).
- Variante com save (SRAM SOP-28 + CR2032): `/CAS2`, `/ASEL` e `$A130F1` PENDENTES; fica para M9.
