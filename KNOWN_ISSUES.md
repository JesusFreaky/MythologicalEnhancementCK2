# Problemas conhecidos

Estado inicial; todos os caminhos referem-se à árvore original em `mod/Mythological Enhancement/`. O relato do mantenedor é evidência de sintomas, não medição independente. A auditoria inicial é estática.

| ID | Prioridade | Problema | Evidência / status |
|---|---|---|---|
| ME-001 | P0 | Lag após transformação em lobisomem, inclusive pausado, decisões lentas e passagem de dias | Relatado em jogo; causa exata a confirmar. `decisions/mythos_werewolf_decisions.txt`, decisão `found_highborn_family_werewolf`: is_high_prio e varredura global any_character → any_bloodline no potential. |
| ME-002 | P0 | Bloodline de matador de dragões após qualquer morte, incluindo IA | Relatado em jogo. `events/mythos_bloodline_events.txt`: MBLOODLINE.41 inicializa limite 10 sob condições restritas; MBLOODLINE.42 verifica contagem do assassino e limite mesmo fora da condição de vítima dragão. Investigar escopos, persistência e inicialização em saves. |
| ME-003 | P0 | Travamento durante desafios / duelos de lobisomens | Relatado. `events/werewolf_challenge.txt`: CHALLENGE.28, .59, .78 e efeitos `common/scripted_effects/mythos_combat.txt`. Investigar repetição, variáveis de dano, saídas e validade dos alvos. |
| ME-004 | P1 | Linhagem incorreta no sistema bancário | Evidência estática: `events/banking_events.txt` BANK.34 referencia BL_blood_of_sigurd; existe BL_banking em `common/bloodlines/mythos_bloodlines.txt`. Validar intenção e corrigir separadamente. |
| ME-005 | P1 | Duelos excessivamente aleatórios em diferenças extremas | Comparação estática: `common/scripted_effects/01_scripted_effects_duels.txt` difere do Less Random Deadly Duels do Vanilla Enhancement. **Aplicado em develop em 2026-12-21** em `01_duel_effects.txt`, com counters em `mythos_duel_counter_triggers.txt`; falta testar no jogo. Chivalry e desafios têm motores próprios e não foram alterados. |

## Fluxo de investigação

- P0: bloqueio crítico, travamento ou corrupção de mecânica central; P1: grave; P2: moderado; P3: menor.
- Reproduzir, registrar versão/save, ativar logs, identificar escopo e medir tempo. Separar causa confirmada da hipótese.
- Antes/depois: registrar resultado, efeitos colaterais, compatibilidade com saves e teste negativo.
- Não corrigir nada durante o estabelecimento da baseline.
