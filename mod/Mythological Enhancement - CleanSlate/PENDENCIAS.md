# Pendencias da juncao

Nestes pontos vale hoje a versao do CleanSlate. A mudanca do Mythological Enhancement ainda nao entrou.

## Ritmo das acoes dos conselheiros (ajustado em 2026-12-19, ainda nao testado no jogo)

Pedido do Arthur: mais rapido que o jogo original, mais lento que no ME antigo, para manter a dificuldade. Regra usada: o meio do caminho entre CleanSlate e ME. Converter provincia (900), assentar tribo (925) e forjar reivindicacao (913) tem os tempos que o Arthur escolheu: 30, 10 e 5 anos. Os eventos de conselheiro que o ME nao mexia seguem o CleanSlate. O Purchase Claims continua no mod.

Tempo medio base, em meses, antes dos bonus por atributo. O atributo do conselheiro ajuda ate 40 (no CleanSlate parava em 22), com 5% por ponto, em todas as acoes; os acidentes ficam mais raros na mesma proporcao.

| Conselheiro | Evento | CleanSlate | ME | Agora |
|---|---|---|---|---|
| Intendente | 920 | 360 | 180 | 270 |
| Intendente | 20214 | 240 | 340 | 290 |
| Intendente | 923 | 480 | 240 | 360 |
| Intendente | 924 | 120 | 240 | 180 |
| Intendente | 925 | 600 | 120 | 120 |
| Intendente | 20206 | 500 | 600 | 550 |
| Intendente | 20208 | 120 | 60 | 90 |
| Capelao | 900 | 960 | 420 | 360 |
| Capelao | 901 | 120 | 60 | 90 |
| Capelao | 902 | 120 | 160 | 140 |
| Capelao | 20037 | 240 | 340 | 290 |
| Capelao | 906 | 240 | 120 | 180 |
| Capelao | 20040 | 220 | 120 | 170 |
| Marechal | 938 | 240 | 120 | 180 |
| Marechal | 939 | 1000 | 500 | 750 |
| Marechal | 941 | 120 | 100 | 110 |
| Marechal | 20221 | 120 | 60 | 90 |
| Mestre espiao | 929 | 120 | 100 | 110 |
| Mestre espiao | 932 | 180 | 120 | 150 |
| Mestre espiao | 935 | 240 | 180 | 210 |
| Mestre espiao | 936 | 240 | 180 | 210 |
| Chanceler | 910 | 100 | 50 | 75 |
| Chanceler | 913 | 360 | 100 | 60 |
| Chanceler | 916 | 120 | 100 | 110 |

## Invocadores, demonios e etereos (2026-12-19, ainda nao testado no jogo)

- Exercito de etereos: nas religioes sem tropa propria, o dono do exercito apontava para a provincia. Agora aponta para o invocador. No mar, aparece na capital.
- Traco Summoner e Chaves de Salomao agora melhoram a chance do exercito, como os textos e comentarios do Mythos ja diziam.
- O texto do exercito agora segue a religiao. Antes havia um texto fixo na frente.
- Demonio da ira agora mata alguem da corte por ano, menos conjuge e familia proxima. Antes procurava vitimas na corte dele, que nao existe.
- Jogador com sangue de demonio nao abdica mais, mas ainda vira satanista. A IA continua abdicando.
- Criaturas sem mestre vivo somem na checagem anual. Summoner completo tambem recebe o evento dos astros.
- Avisos novos (em ingles, como o resto do mod) nos contratos e nas descricoes.
- Decidido pelo Arthur: banir o Mephistopheles nao cancela a morte em 24 anos.

## Limite de estilos de vida (2026-12-19, ainda nao testado no jogo)

Pedido do Arthur: 3 estilos por personagem (antes 1), e um so caminho de magia por personagem.
- Regras em common/scripted_triggers/me_lifestyle_triggers.txt. Os eventos, decisoes e efeitos usam can_gain_lifestyle_X_trigger, que confere vaga, se ja tem o traco e os opostos.
- Summoner, Alchemist, Enchanter, Herbalist e Necromancer excluem uns aos outros. O Necromancer nao entrou na lista de opostos do traco porque ela da +200 de opiniao entre opostos. A exclusao dele fica nos gatilhos.
- Quem estuda magia (foco de magia ou aprendiz de mago) so pega 2 estilos comuns: a terceira vaga fica guardada para o caminho.
- Quem comeca a estudar ja com 3 estilos comuns nao conclui, porque nao ha vaga.
- Hermeticos e lojas guerreiras: com vaga, ganha mais um estilo. Sem vaga, troca um dos tres da sociedade. Antes apagavam os outros estilos.
- Fora do limite: votos de celibato, como antes, e personagens que ja nascem prontos na historia ou em eventos.

## Sucessao (2026-12-19, ainda nao testado no jogo)

Pedido do Arthur: sem gavelkind, porque desmonta imperios. A excecao sao os pagaos tribais.
- Primogenitura e a lei padrao de reinos feudais (inclusive pagaos) e de tribos que nao sao pagas, e nao exige mais administracao avancada.
- Pagaos tribais continuam com gavelkind, a pedido do Arthur, para nao ficarem fortes demais. Ao virarem feudais ou deixarem o paganismo, passam para primogenitura na virada anual.
- Continuam com lei propria: Papa, bispados e teocracias, republicas (Veneza), muculmanos, nomades, corte de sangue, Sacro Imperio e Bizancio eletivos, tanistry celta.
- Quem ja tiver gavelkind passa para primogenitura ao carregar o jogo ou na virada anual (`events/me_succession_events.txt`).
- Golpes de faccao nao impoem mais gavelkind. A regra de mundo estilhacado com gavelkind ainda funciona se for escolhida.

## Teste de 38 anos (1066 a 1104), em 2026-12-19

Um jogador, sem travamento registrado. As correcoes abaixo entraram depois do teste e ainda nao rodaram no jogo.
- No arquivo salvo de 1104: 105 lobisomens e 2 vampiros entre 17.511 vivos; a maior linhagem tem 80 membros vivos (Rurik); nenhuma se espalhou sozinha. A populacao cai devagar, como nos saves antigos do ME e do VE.
- Corrigidos: 26 condados definidos duas vezes, egipcios antigos (agora `old_egyptian`) que tinham virado a mesma cultura dos egipcios do CleanSlate, governo draconico teocratico fora do grupo, desafio dos lobisomens ao suserano, fome dos vampiros com doenca, linhagem do cacador de monstros, chamas da pureza, textos de pureza e de monstros, 14 eventos sem intervalo e cerca de 270 linhas com nome errado ou traco inexistente.
- Ficaram, por serem so aviso ou imagem: eventos sem figura, cores e figuras de brasao fora da faixa, modelos de elmo ausentes, `tp_wall_3` em b_laroda e o dono de c_julfar em 1170 (nasce em 1190).

### Magos demais
Cerca de 1.000 vivos (6%) tem um dos quatro tracos de mago. O jogo sorteia esses tracos como se fossem educacao comum ao criar o mundo. Ja era assim no ME. Para deixar raro, testar `random = no` em novice_mage, eldritch_scholar, veteran_wizard e arcane_master. Arthur respondeu em 2026-12-19 que ja era assim no ME; fica como esta.

## CleanSlate e ME reescreveram o mesmo trecho (0)


## Janelas e retratos (conferido a mao)
- `interface/highlighted_ruler.gui`: o CleanSlate desligou esse arquivo de proposito; mantido assim.
- Retratos: 3 ajustes pequenos de roupa do ME ficaram de fora (roupa romana antes de 770, coroa de lideres camponeses, prioridade das sobreposicoes francesas).

## Saude, ferimentos e idade (conferido bloco a bloco)
- Entraram as regras de idade por raca, imunidade de vampiros, deuses, demonios, etereos e mortos-vivos, a praga zumbi, a gravidez por raca e as linhagens do ME.
- Ficou a versao do CleanSlate nos trechos em que o ME so tinha a versao antiga do jogo: efeitos de peso, 3005, 301, 457, 50010 (opcoes), 72008, 86102 (dinheiro), signo de Capricornio e limpeza de marcadores ao sair de sociedade.
- `events/me_support_events.txt` (novo): bencaos, maldicoes e venenos da magia no nascimento (parte de HFP.20403) e marcadores da reforma das religioes do ME (parte de 670). O resto desses dois eventos continua na lista acima.
- O veneno que liga `baby_poisoned_lunatic` nunca teve efeito no ME original e continua sem efeito.
- RIP.13403 (CleanSlate): le os marcadores `pogrom_target` e `pogrom_target_selected`, que o CleanSlate deixou de ligar. Muda so o texto do evento.

## Personalidade e estilo de vida (conferido bloco a bloco)
- Entrou a regra do ME em que ninguem perde traco por ter mais de 5; as ambicoes budistas continuam tirando. Entraram tambem quailfooted em 65071 e 65074 e a protecao dos filhotes de lobisomem em 65020.
- Ficou o CleanSlate em `lifestyle_event.txt`: quase todos esses eventos so rodam sem a DLC Way of Life, e a trava LE_ST evita duas sequencias ao mesmo tempo. Os limites de dinheiro do ME (65034, 65155, 65160) tambem ficaram de fora.
- A recontagem de virtudes (MYTH.56) ja roda em outros pontos do mod, entao nao foi repetida em cada evento.

## Lobisomens, sociedades secretas, reforma, artefatos e caca (conferido bloco a bloco)
- Entraram os lobisomens nos eventos de sangue de lobo, as religioes do ME (e o satanismo) em todas as regras centrais de comunidades secretas, os dois icones ortodoxos como reliquia e a protecao dos etereos na caca.
- O CleanSlate esquecia o paganismo helenico em `province_with_secret_religious_community_of_root`; incluido junto.
- Reforma: as religioes do ME ganharam titulo religioso e coroa na abdicacao, e nao perdem mais os nomes dos deuses.
- Ficou o CleanSlate nos demais artefatos (MNM.9007, 9025, 9028, 9100 a 9136): o ME trazia a versao antiga do jogo, com diferencas pequenas de chance e de dinheiro.

## Taticas de batalha (conferido bloco a bloco)
- Arthur escolheu as do ME (2026-12-19), na sintaxe do CleanSlate. `berserker_charge_tactic` e `desert_ambush_tactic`, que o ME tinha em dobro, viraram uma so cada.
- Ficou a correcao do CleanSlate em swarm_volley, awesome_advance, awesomer_charge e slow_advance: basta uma das tropas em quantidade para a tatica ficar mais provavel.

## Linhagens e lobisomens consertados (erros que ja vinham do ME)
- Sangue divino: a condicao de SPECIES.2 so passava a linhagem quando os dois pais tinham sangue divino. Agora passa tambem com um parceiro humano.
- As regras do CleanSlate sobre a religiao do fundador nao conheciam as religioes do ME, e a linhagem criada por esses fundadores ficava inativa.
- Filhote com so a mae lobisomem herda o controle dela; adulto marcado como filhote passa pelo teste de virar lobisomem.
- `BL_blood_of_demeter`, `BL_blood_of_random_1` a `9` e `boudica_bloodline` existem, mas nada as cria.
- `indomitable_bloodline` e `bloodline_shiite_leader` sao lidas pelo CleanSlate e pelo jogo original, mas nenhuma linhagem as tem.
- O desafio de alcateia le `attack_missed` e `attack_morale_3`, que nada liga. So muda o texto ou o bonus de moral; nao mexido.

## Cadeia de linhagens, sangue de Sigurd e peso dos lobisomens
- Forge Bloodline pede 5000 de prestigio e sobe 5000 a cada uma concluida pelo mesmo personagem (variavel `forged_bloodlines_count`). Nao gasta o prestigio.
- Um jogador pode fundar uma linhagem de cada caminho: assassinato, guerra, paz, construcao, governo, familia, fe e tecnologia. Hibridas ocupam dois caminhos. A IA continua limitada a uma linhagem criada.
- Sigurd: a meta de dragoes mortos era uma variavel gravada so no inicio da campanha. Sem ela a conta virava 0 >= 0, e quem matasse qualquer pessoa ganhava a linhagem. Agora a vitima tem que ser dragao, o minimo e 10, e as metas se regravam todo ano. O mesmo valia para o banqueiro, o cacador de monstros e o sangue vil.
- SPECIES.17 agendava 12 eventos por ano para todo personagem vivo. Agora so para lobisomem, vampiro, religiao draconica, governante zumbi e banqueiro. Quem vira uma dessas especies no meio do ano entra na conta no proximo pulso anual.
- WEREWOLF.2, 47 e 48 (cura) saem do evento mensal, em vez de serem testados em todos os personagens.
- SPECIES.2: a chance de nascer filhote sem pais lobisomens cai de 5% para 1% quando tambem nao ha avos lobisomens nem a linhagem.
- Conferir no jogo: a ambicao Forge Bloodline aparecer de novo depois da primeira linhagem; tempo por ano em campanha longa.

## Eventos modificados do ME (conferido bloco a bloco)
- Entraram: magos no nascimento e na gravidez (MYTHMORE.63 a 66, por `mesupport.3`), convite para a Scholomance, adulto que vira mago, atracoes magicas em banquetes, descoberta de vampiros e lobisomens pelo conselheiro (MONSTER.12), heresias nordicas e kemeticas, mortos-vivos e prosperidade, especie da esposa gerada e do comandante achado.
- Consertos de erros do ME: a maldicao do herbalista ia para o mago; as marcas `norse_pagan_reformation` e `kemetic_pagan_reformation` nunca eram ligadas (o certo e `norse_reformation` e `kemetic_reformation`); `inquisitor` testava sociedade do jeito errado; em MNM.70100 a regra de descobertas estava ao contrario.
- Ficou o CleanSlate: HF.25200 (so muda a ordem de preferencia dos lutadores), 30101 e 30102 (ja tratam imortais), nomes do cao em WoL.5290, RIP.4014 e RIP.4041, bonus de religiao reformada para quem joga sem a DLC Holy Fury (670).
- Prosperidade: o ME olhava se o conselheiro era morto-vivo. Agora vale a cultura do dono da provincia, em um lugar so (`00_province_effects.txt`).

## Ultimos 217 trechos (conferidos um a um)

Integrados: lojas de guerreiros do ME, revoltas contra monstros, seducao, teologia, governos, leis de sucessao e de conselho, sociedades, titulos menores, votos, faccoes, travessias, reformas de religiao, decisoes, inicios alternativos, santos e ancestrais, opiniao da China, idades por raca, governantes mitologicos e provincias.

Mantidos como no CleanSlate, de proposito:
- `succ_gavelkind` e `succ_elective_gavelkind`: o ME tinha desligado os dois; aqui continuam funcionando.
- Padroes de voto do conselho, notas do papa, notas de conselheiros e `bad_soldier`: o CleanSlate ja cobre ou e so numero de balanceamento.
- `succ_turkish_succession`, `succ_open_elective`, `true_cognatic_succession`, `tribal_organization_1` a `4`, `tax_levy_law_*`: o CleanSlate ja faz o mesmo.
- Edificios bizantinos tribais, biblioteca, universidade, anfiteatro, piramide asteca, guardiao dos tomos: numeros e limites do CleanSlate.
- Icones de religiao, listas de nomes de gatos e caes, castas, `hold_nerge`, `title_ishad`: escolha de aparencia ou correcao do CleanSlate.
- ADV.1, ZE.22909, 39601, 39240, WoL.5035, HFP.11000, RIP.11053, HF.10056: a versao do CleanSlate ja cobre o ME.

Diferencas que ficaram de fora:
- Novgorod-Seversky nomade de 1180 (personagem 268450): o ME deixava o ducado sem condado.
- O ME proibia dragoes de usar o governo nomade; sem um governo no lugar, o personagem poderia ficar sem governo valido.
- Buhairya, Al Alamayn, Quattara e Duqm nao existem no mapa do CleanSlate.

## Os 288 blocos que o CleanSlate removeu, renomeou ou juntou (conferidos um a um)

Integrados agora (patch_288.py):
- Doencas: marcas do ME passaram para os nomes do CleanSlate (consumption, slow_fever, camp_fever); mortos-vivos, deuses, demonios e etereos nao pegam doencas comuns.
- Conselho: o espiao descobre lobisomens e vampiros; o capelao nao converte deuses nem condenados; etereos nao se ferem; o capelao pode cair nas heresias do ME.
- Decisoes de conversao, sacrificio, fogo de dragao, canibalismo e companhias mercenarias com as regras do ME.
- Edificios nahua: o ME usava o nome antigo (nahuatl); agora aponta para o nome do CleanSlate, e zumbis nao constroem.
- Apelidos, casas de dragoes, matilha de caca, atenistas na astronomia e nomes dos deuses nas religioes reformadas do ME.

Ja estavam cobertos:
- 76 linhagens: a unica mudanca geral do ME era tirar a marca `created_bloodline`; a cadeia de linhagens ja cuida disso.
- Batalhas, feridas, prosperidade, sangue de Apolo nos medicos, apelido do sacrificador e loja kemetica.

Mantidos como no CleanSlate, de proposito:
- 54 eventos de artefatos: o ME so encurtava a duracao da opiniao (10 ou 15 anos para 5) e limitava o ouro.
- 24 eventos de conselheiros: so mudava a frequencia.
- `weaken_vassal_plot` e `plot_weaken_fellow_vassal`: desligados nos dois mods.
- Marcas `character_was_*`: o CleanSlate trocou o sistema.
- Deuses com personagem vivo como nome de deus da religiao: o comando do ME nao existe no jogo original e ficou de fora.

## Os 48 itens pequenos (conferidos um a um)

Integrados (patch_48.py):
- Bandeiras do ME: c_marsan, d_essex, d_estonia, d_man, d_milano, d_the_isles, e_russia, k_papacy, k_papal_state.
- Textos com as religioes do ME: adjetivo, seguidor, livro sagrado, despedida de sociedade secreta, reforma, piratas e casa de culto dos mortos-vivos.
- Ingredientes de magia: o ME marcava o artefato, o CleanSlate guarda o alvo no evento. Os eventos de pocao do ME nao enxergavam a escolha; agora usam o jeito do CleanSlate, com os 11 ingredientes do ME.

Erros consertados:
- O teste do ingrediente 1 olhava o ingrediente 2 (vinha do CleanSlate).
- A opcao do segundo ingrediente gastava o primeiro (vinha do ME).
- Seguidor finlandes sem nome (vinha do CleanSlate).
- Operador `= =` no lugar de `==` em 13 linhas de 3 arquivos (entrou na nossa juncao).

Mantidos como no CleanSlate, de proposito:
- `generalstuff.gfx` e `highlighted_ruler.gui`: o ME so tinha uma versao mais antiga do jogo.
- d_wallachia: o titulo nao existe no CleanSlate.
- Nomes dos deuses greco-romanos, Sol, Marte, temperatura, relacao com o personagem e personalidade: a versao do CleanSlate cobre.
- `GetComplimentAdjective` e `GetInsultAdjective`: nenhum texto em ingles usa.
- As 2 marcas `faction_succ_ultimogeniture_ultimatum_timer`: ja estao no mod, em `00_event_modifiers.txt`.
