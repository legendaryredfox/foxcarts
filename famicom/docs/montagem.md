# Montagem, foxcarts Famicom v1.1

Rascunho (fase 7). Nada disto foi executado: a placa ainda não foi fabricada. Ferramentas: ferro com ponta fina, solda 60/40 ou sem chumbo, fluxo, alicate de corte, multímetro.

## Antes de soldar

1. Inspecione a placa: fingers sem riscos, 60 pads limpos, nenhuma trilha cortada.
2. Confirme a espessura: ~1,2 mm no paquímetro.
3. Separe a BOM (`famicom/docs/bom.md`). Não solde os CIs agora: só os soquetes.

## Ordem de solda

1. **Capacitores C1–C6** (100 nF, sem polaridade). Corte as sobras pelo lado de baixo.
2. **Soquetes**, do menor para o maior: U5, U6 (DIP-14), U4 (DIP-16), U3 (DIP-20), U2 (DIP-28), U1 (soquete PLCC-32 de furo passante; o chip PLCC SST39SF040-70-4C-NHE entra no soquete, com o chanfro do canto alinhado ao pino 1; use extrator de PLCC). Respeite a marca do pino 1 (chanfro do soquete no desenho da serigrafia). Solde dois pinos opostos, confira o assentamento, depois o resto.
3. **Jumpers de solda**, ver abaixo.
4. **Limpe** o fluxo com álcool isopropílico.
5. Faça os **testes sem energia** (`docs/teste.md`, parte 1). **Só então** coloque os CIs nos soquetes, com o pino 1 alinhado.

## Jumpers

| Jumper | Função | Estado de fábrica |
|---|---|---|
| JP1 (3 vias) | Espelhamento: vertical, horizontal ou controlado pelo bit 7 do registrador (via JP2) | **PENDENTE**: definir o padrão na revisão do esquema (D8) |
| JP2 (2 vias) | Liga `Q7` do latch ao `CIRAM A10` (1-screen) | **PENDENTE**: o sentido de `Q7` para 1-screen ainda precisa de confirmação no nesdev (esquema-conceitual, ponto sobre CIRAM) |

Antes de fechar um jumper, confirme no esquemático (`famicom/hardware-v1.0/foxcart.kicad_sch`) qual pad vai para qual net.

## Cuidados

- Nada de CI no soquete durante a primeira alimentação.
- Não toque nos fingers com os dedos sujos; limpe com álcool.
- Soquete da flash: se a carcaça não fechar, troque por soquete mais baixo ou solde direto (perde a troca fácil).
