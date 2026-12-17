# Roadmap

Prioridade permanente: estabilidade e performance antes de conteúdo novo. Os números representam metas, não versões já entregues.

| Etapa | Versão alvo | Objetivo | Critério de passagem |
|---|---|---|---|
| 01 | 0.1.0 | Baseline original e documentação | Inventário e hashes íntegros, nenhuma alteração de gameplay |
| 02 | 0.1.0 | Auditoria estática | Backlog com evidência, prioridade e testes |
| 03 | 0.1.1-RC1 | Performance dos lobisomens | Pausa, decisões e avanço diário próximos do controle humano |
| 04 | 0.1.1-RC2 | Bloodlines indevidas | Casos positivos e negativos de mortes, IA incluída |
| 05 | 0.1.1-RC3 | Estabilidade de desafios | Encerramento garantido, dano e limpeza de contexto |
| 06 | 0.2.0 | Consolidação | Regressões aprovadas no jogo e changelog |
| 07 | 0.3.0 | Personal Combat Overhaul | Superioridade coerente, três motores avaliados |
| 08 | 0.4.0 | Genetics & Traits | Herança e distribuição humana/sobrenatural validadas |
| 09 | 0.5.0 | Warfare Overhaul | Táticas, retinues e tropas especiais compatíveis |
| 10 | 0.6.0 | Economic & Realm Overhaul | Flogi modular, leis/governos/tecnologia sem regressão |
| 11 | 1.0.0 | Primeira grande versão estável | Campanhas longas, performance, instalação e documentação |

## Ordem de trabalho

1. Auditar sem corrigir indiscriminadamente.
2. Abrir branch de bug a partir de develop; validar cada alteração isolada.
3. Revisar diff, executar testes estáticos e pedir testes reais ao mantenedor.
4. Integrar em develop mediante revisão; promover a main após aceitação.
5. Não declarar uma RC estável sem evidência. Manter tag e baseline recuperáveis.

O Vanilla Enhancement é referência de comparação. Rotas, guildas, definições de bloodlines e outros arquivos já idênticos não devem ser reimportados sem motivo. O Flogi tem dependências cruzadas e deve ser modularizado.
