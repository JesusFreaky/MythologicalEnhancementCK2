# Protocolo de testes CK2

## Controle de baseline

- Verificar SHA-256 do arquivo-fonte e de cada arquivo do manifesto; nenhum arquivo original deve mudar na 0.1.0.
- Comparar diffs por caminho, preservar codificação e fins de linha.
- Registrar checksum do jogo, versão, DLCs, configuração de velocidade, hardware e data inicial.
- Usar cópias de saves; nunca substituir a única campanha. Guardar error.log e game.log em ambiente local, fora do Git.

## Matriz de regressão inicial

| Caso | Procedimento | Aceitação |
|---|---|---|
| T01 | Iniciar campanha humana, pausar e abrir decisões 3 vezes | Interface responsiva; registrar tempo e logs |
| T02 | Mesmo cenário após virar lobisomem, com e sem painel de decisões | Comparar com T01; ausência de congelamento |
| T03 | Medir 365 dias na mesma velocidade e condições, humano vs lobisomem | Registrar segundos reais, repetir 3 vezes e comparar medianas |
| T04 | Matar humano como jogador e observar IA fazendo o mesmo | Nenhuma bloodline de matador de dragões indevida |
| T05 | Matar dragões elegíveis e verificar limite configurado | Crédito apenas a mortes elegíveis e ao assassino correto |
| T06 | Repetir T04/T05 em save existente e partida nova | Sem duplicação indevida, contagem e inicialização consistentes |
| T07 | Desafio normal, empate, incapacidade e morte de participante | Encerramento válido, sem loops e flags residuais |
| T08 | Duelo 300 vs 50 e invertido, e pares próximos | Após overhaul: superior vence em condições normais; exceções explicadas |
| T09 | IA, governos, herança, sociedade, tropas e artefatos | Sem regressão nas funcionalidades preservadas |
| T10 | Campanha 200 anos (novos saves e versões aceitas) | Registrar falhas, crescimento populacional e performance |

## Relatório

```
Commit/tag:
Versão CK2/DLCs:
Data e save (cópia):
Caso:
Repetições / tempos:
Resultado (PASS/FAIL/NÃO EXECUTADO):
Logs e observações:
```

Validação estática não é substituta para teste de jogo. Nenhum caso foi executado em CK2 na etapa de baseline.
