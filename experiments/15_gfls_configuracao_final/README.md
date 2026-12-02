# Fase 15: GFLS na configuração calibrada

## Pergunta

Na ablação da fase 13, a GFLS aparece só sobre a GLS pura, onde não muda o resultado
(22 contra 21 instâncias no ótimo), e todas as outras variantes rodam com ela ligada. A
GFLS contribui na configuração final?

## Protocolo

- GLS na configuração calibrada pelo irace (fase 11): `alpha = 0,997`, `rounds = 79`,
  `maxpen = 3`, substituição e arrependimento ligados, `calibrate` desligado.
- Única diferença entre as variantes: `SSO_GLS_GFLS` = 1 ou 0.
- 94 instâncias de referência, 3 execuções de 0,55 s, construção inicial dentro do
  orçamento, cada variante presa a um núcleo (`taskset`).

```bash
bash experiments/15_gfls_configuracao_final/scripts/run_gfls.sh
python3 experiments/15_gfls_configuracao_final/scripts/analyze.py
```

O script chama o bash explicitamente: no zsh, `env $VAR` não separa a variável em
palavras, e os parâmetros após o primeiro seriam ignorados. Confira a linha `CONFIG` no
início de cada `.log`.

## Resultados (`results/summary.md`)

| | Com GFLS | Sem GFLS |
|---|---:|---:|
| Instâncias no ótimo | 90/94 | 85/94 |
| Execuções no ótimo | 270/282 | 255/282 |
| Gap médio | 0,30% | 1,19% |
| Tempo médio | 0,10 s | 0,22 s |

Com GFLS, o custo médio é menor em 9 instâncias e não é maior em nenhuma. O resultado com
GFLS coincide com o da GLS calibrada na fase 13 (90/94 e 270/282).

## Interpretação

Na GLS pura, o gargalo é o teste de SLA, O(n·Vmax) por candidato que passa pelo filtro de
Δh, e a GFLS só evita trabalho barato: o número de rodadas em 0,55 s praticamente não muda
(345 contra 356 na fase 13). Com a avaliação incremental, o teste de SLA fica barato, o
custo passa a ser a varredura das vizinhanças, e é isso que a GFLS reduz. Ela também
restringe os pares da substituição, que ainda usa a verificação completa. Essa explicação é
coerente com os dados, mas não foi medida diretamente.
