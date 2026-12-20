# Monitor de desync

1. Abra o `MonitorDesync.exe` antes do CK2 e digite seu nome no jogo.
2. Compare o **código do mod** com o dos outros jogadores. Se for diferente, rode o `AtualizarMod.exe`.
3. Jogue com a janela aberta. Quando o log registrar um desync, o monitor avisa e, uns 30 segundos depois, monta um `.zip`.
4. Mande o `.zip` ao Arthur. Ele fica em `Documentos\Paradox Interactive\Crusader Kings II\monitor desync`.

O `.zip` tem os logs da partida (com os nomes e números de Steam dos jogadores e o chat), o save mais recente se houver, a lista de hashes dos arquivos do mod e o arquivo `dlc_signature`.
O monitor só lê os arquivos do jogo e não envia nada pela internet.
Quem tem Python pode rodar `monitor_desync.py` direto.
