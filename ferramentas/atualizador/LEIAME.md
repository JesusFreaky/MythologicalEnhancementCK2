# Atualizador do mod

## Para quem joga
1. Baixe o `AtualizarMod.exe` na página de releases do repositório (release "atualizador").
2. Coloque o arquivo na pasta `Documentos\Paradox Interactive\Crusader Kings II\mod`.
3. Dê dois cliques sempre que quiser atualizar. Na primeira vez ele baixa o mod inteiro; depois, só o que mudou.

Ele também instala o descritor `.mod`, então o mod aparece no launcher sem passo extra.
Se o Windows SmartScreen avisar, clique em "Mais informações" e "Executar assim mesmo" (o .exe não é assinado).
Quem tem Python pode rodar `atualizar_mod.py` direto, com o mesmo efeito.

## Como funciona
- Segue o ramo `main`: só o que for aprovado ali chega aos jogadores.
- Compara cada arquivo pelo hash do git e baixa só os diferentes, conferindo o hash depois do download.
- Confere o conteúdo de todos os arquivos em toda execução, mesmo se a versão não mudou.
- Tudo na pasta do mod que não é da versão publicada vai para `Mythological Enhancement - CleanSlate - sobras`, ao lado dela. Nada é apagado.
- No fim mostra a versão do mod. No multiplayer, todos precisam ver a mesma versão antes de jogar.
- Se faltam mais de 400 arquivos, baixa um pacote único (cerca de 200 MB); se faltam poucos, baixa só eles.
- Usa 2 chamadas à API do GitHub por execução; se a API estiver limitada, baixa o pacote completo.

## Para o Arthur (publicar uma versão)
Todo o trabalho vai direto em `develop`. Quando uma versão estiver pronta para os amigos, abra um PR de `develop` para `main` e faça o merge.
O `.exe` é gerado sozinho pelo GitHub Actions quando o atualizador muda em `main`, ou manualmente em Actions > "Gerar atualizador (.exe)" > Run workflow.
