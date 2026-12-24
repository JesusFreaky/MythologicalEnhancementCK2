# Diretrizes para manutenção

## Prioridades
1. Estabilidade, performance e integridade de saves antes de conteúdo adicional.
2. Preservar a identidade sobrenatural e funcionalidades existentes.
3. Vanilla Enhancement é referência técnica, não substituto geral da lógica Mythos.

## Baseline e versionamento
- v0.1.0 deve ser preservada byte a byte; não regravar encodings, normalizar EOL, renomear, remover backups originais ou sobrescrever assets.
- A árvore importada fica em `mod/Mythological Enhancement/`. O descritor externo é auxiliar; não alterar o descriptor.mod original na baseline.
- Só dois ramos: develop (trabalho, commits diretos) e main (versão que os jogadores baixam pelo atualizador). Não criar ramos por correção. main só recebe develop quando o Arthur pedir ("publica"). Não fazer force-push ou reescrever tags.
- Uma correção por objetivo, commits pequenos e explicados. Não alterar mecânicas não relacionadas.
- Não publicar arquivos do CK2 original, saves, logs, credenciais ou ZIPs de referência. Não incluir conteúdo adicional sem autorização.

## CK2
- Tratar scripts como Clausewitz/CK2, não aplicar semântica de CK3 automaticamente.
- Nunca inventar sintaxe nem trazer comandos do CK3 ou de outros jogos (regra do Arthur). Todo trigger, effect e bloco novo precisa já existir, no mesmo contexto, nos arquivos do CK2 ou do CleanSlate; na dúvida, não usar. Antes de publicar, conferir "Unknown trigger-type" e "Unknown effect" no error.log: em 23/12/2026 um trigger inexistente deixou vazia a meta de uma ambição e derrubou o jogo.
- Verificar ROOT/FROM/PREV, escopos de personagem/título/província, event_target e variáveis.
- Avaliar custo de any_character, any_playable_ruler, any_province e verificações em potential/allow e on_actions; evitar varreduras globais repetidas.
- Conferir IDs, namespaces, triggers/effects, on_actions, condições de encerramento e flags temporárias.
- Preservar a codificação e terminações de linha existentes; tratar arquivos binários como binários.
- Antes de importar de referência: comparar conteúdo, identificar dependências, manter unidades/traits/bloodlines/governos sobrenaturais e evitar dupla contagem de atributos.

## Entrega
- Atualizar CHANGELOG.md, KNOWN_ISSUES.md, TESTING.md e ROADMAP.md conforme necessário.
- Distinguir constatação estática de hipótese e teste real. Não declarar que o CK2 foi executado se não foi.
- Informar arquivos alterados e efeitos colaterais, necessidade de nova campanha e formas de rollback.
- Obter autorização antes de mudanças destrutivas, remoção de funcionalidades ou rebalanceamento abrangente.
