# Inventário dos sistemas — baseline 0.1.0

O inventário abaixo registra sistemas identificados pelos arquivos, não garante funcionamento em runtime.

| Área | Arquivos / diretórios de referência |
|---|---|
| Licantropia | decisions/mythos_werewolf_decisions.txt; events/werewolf_challenge.txt; common/scripted_effects/mythos_combat.txt |
| Vampiros e dragões | decisions/mythos_vampire_decisions.txt; decisions/mythos_dragon_decisions.txt; common/traits/01_races.txt; common/traits/02_race_levels.txt |
| Outras criaturas e magia | decisions/mythos_magic_decisions.txt; mythos_zombie_decisions.txt; events/mythos_events.txt; eventos de caçadores |
| Traits e genética | common/traits/01_ a 19_ (um arquivo por grupo; a ordem dos arquivos e dos blocos é a ordem dos ícones no jogo e muda os saves) |
| Bloodlines | common/bloodlines/mythos_bloodlines.txt; events/mythos_bloodline_events.txt; banking_events.txt; definições vanilla expandidas |
| Combate pessoal | common/scripted_effects/01_scripted_effects_duels.txt; events/chivalry_duel_events.txt; challenges sobrenaturais |
| Ordens e guildas | common/societies/chivalry_socities.txt; mythos_societies.txt; decisões e eventos chivalry |
| Comércio | common/trade_routes/Flogi's Techmod Trade Routes.txt (nove rotas adicionais) |
| Exércitos | common/combat_tactics/{00_combat_tactics,mythos_tactics}.txt; special_troops/mythos_troops.txt; retinue_subunits/ |
| Reinos, governos e leis | common/governments/; common/laws/; decisions/mythos_government_decisions.txt; events/rdu_events.txt |
| Economia e construções | common/buildings/; common/technology.txt; events/banking_events.txt |
| Artefatos | common/artifacts/; common/artifact_spawns/; events/mta_artifacts_events.txt |
| Religiões e cultura | common/religions/; common/religion_features/; common/cultures/; common/religion_modifiers/ |
| Ambientação | VIET_*.txt; history/; localisation/; interface/; gfx/; map/ |
| Eventos globais | common/on_actions/mythos_on_actions.txt e on_actions dos componentes integrados |

## Ambições e focos

- Ambições novas: common/objectives/mythos_ambitions.txt (prefixo `obj_mamb_`), conclusão em events/mythos_ambition_events.txt (`MAMB`). As antigas chamam MAMB.1 (Light), MAMB.2 (Medium) ou MAMB.3 (Great), uma vez por personagem.
- Focos: decisions/mythos_focus_decisions.txt e events/mythos_focus_events.txt (`MFOC`), no on_focus_pulse. Intervalo das ações por modificador `mfoc_cd_*`.

## Britannia

- Eventos em events/mythos_britannia_events.txt (`BRITANNIA`), guerras em common/cb_types/mythos_britannia_cbs.txt. Flags globais: `pendragon_claims_england`, `pendragon_claims_north`, `saxon_coalition_done`, `morgana_arrived`, `camlann_dead_rose`.

- Lendas: decisions/mythos_britannia_decisions.txt e events/mythos_britannia_legends_events.txt (`BRITLORE`). Flags globais: `round_table_founded`, `found_the_holy_grail` (a mesma do jogo base), `offas_dyke`, `bretwalda_proclaimed`, `giants_causeway`, `camelot_built`, `dragons_over_britain`. A Excalibur só fica ativa para o Arthur ou quem tem a flag de personagem `excalibur_worthy`.

## Ibéria

- Eventos em events/mythos_wyrm_events.txt (`WYRM`), decisões em decisions/mythos_wyrm_decisions.txt, guerra em common/cb_types/mythos_wyrm_cbs.txt, gatilhos em common/scripted_triggers/mythos_wyrm_triggers.txt. Flags globais: `iberia_powers_setup`, `council_of_wings`, `tiamat_released`, `tiamat_devoured`, `tiamat_sleeps`. O hospedeiro de Tiamat tem a flag `tiamat_host` e a variável `tiamat_hunger` (faixas em 3, 6 e 10).
- Culturas `draconic`, `helscale` e `jadescale` no grupo `dragon_culture_group`. Gatilhos para dragões usam o grupo, não `culture = draconic`.
- O último Dragonborn: events/mythos_dragonborn_events.txt (`DBORN`) e decisions/mythos_dragonborn_decisions.txt. Flag `last_dragonborn` no personagem e `last_dragonborn_lives` global; variáveis `dborn_souls` (para gastar) e `dborn_slain` (total). Personagens 268957 a 268964, dinastia 1049541 (Septim), linhagem `BL_septim`, condado c_lleida. O gatilho `is_septim_line_trigger` limita tudo à linhagem.
- Corte de Jade: arquivos mythos_jade_court (`JADE`). Flag `jade_court`; variáveis `jade_secrets` (para gastar) e `jade_truth` (3 revela Tiamat). Flags globais `tiamat_exposed` e `jade_web_pulled`.
- Clãs do Norte: arquivos mythos_clans (`CLANS`). Variável `clan_oaths`, flag `clan_sworn` em quem jurou, flags globais `clans_high_king` e `roncesvalles`. Guerra `roncesvalles_war`.
- O mundo reage: arquivos mythos_dragonworld (`WDRAG`). Caçadores do Papa a cada 20 anos no máximo, decisão nórdica `wdrag_sigurd`, Covadonga uma vez por campanha (`covadonga`, guerra `covadonga_war`, Pelayo com a flag `is_pelayo`), e as decisões de Tarasque e Apalala.

## Fonte e integridade

- Arquivo fornecido: Mythological Enhancement.zip (conteúdo RAR5, apesar da extensão).
- SHA-256 do arquivo original: `7d00988f4d13a9ae0c37dc7856df8006ae704cfa4d1a9a085166200537cab9f9`.
- 4.869 arquivos; 1.162.962.368 bytes extraídos. Maiores grupos: gfx (4.084), common (234), history (155), interface (145), events (119), localisation (74), decisions (34) e map (22).
- O manifesto de importação contém tamanho e hash por arquivo da árvore original.
- CK2 vanilla e Vanilla Enhancement são usados apenas como referências locais; não fazem parte desta importação.
