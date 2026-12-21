# -*- coding: utf-8 -*-
"""Monitor de desync do Mythological Enhancement - CleanSlate.

Deixe aberto enquanto joga. Ele acompanha os logs do CK2 em tempo real, avisa
quando aparece um desync e guarda logs, save e a impressao digital do mod em um
.zip. So le os arquivos do jogo: nao muda nada nele e nao envia nada pela internet.

Uso: monitor_desync.py ["C:/.../Paradox Interactive/Crusader Kings II"]
Python 3.8+ sem dependencias.
"""
import hashlib, os, re, shutil, sys, time, zipfile

NOME_MOD = "Mythological Enhancement - CleanSlate"
IGNORAR = {".atualizador_manifesto.json"}
SINAIS = re.compile(rb"outofsynch|OOS detected|Out of sync!|<<< Mismatch", re.I)
INTERVALO = 1.0      # segundos entre leituras
ESPERA_ZIP = 30      # segundos depois do aviso, para o jogo terminar de gravar
IDADE_SAVE = 600     # so guarda save gravado nos ultimos 10 minutos


def pasta_ck2():
    if len(sys.argv) > 1:
        return os.path.abspath(sys.argv[1])
    casa = os.path.expanduser("~")
    for docs in ("Documents", "Documentos", "OneDrive/Documents", "OneDrive/Documentos"):
        p = os.path.join(casa, *docs.split("/"), "Paradox Interactive", "Crusader Kings II")
        if os.path.isdir(os.path.join(p, "logs")):
            return p
    sys.exit("Nao achei a pasta do CK2 em Documentos. Passe o caminho dela como argumento.")


def impressao_digital(mod):
    """Hash de cada arquivo do mod. Igual em todos os PCs se o mod for identico."""
    linhas = []
    for pasta, _, nomes in os.walk(mod):
        for nome in nomes:
            p = os.path.join(pasta, nome)
            rel = os.path.relpath(p, mod).replace(os.sep, "/")
            if rel in IGNORAR:
                continue
            h = hashlib.sha1()
            with open(p, "rb") as f:
                for bloco in iter(lambda: f.read(1 << 20), b""):
                    h.update(bloco)
            linhas.append("%s  %s" % (h.hexdigest(), rel.lower()))
    linhas.sort(key=lambda l: l[42:])
    texto = "\n".join(linhas)
    return hashlib.sha1(texto.encode("utf-8")).hexdigest()[:8].upper(), len(linhas), texto


class Sessao:
    """Uma abertura do jogo: copia o que cada log recebe, antes que o jogo apague."""

    def __init__(self, ck2, saida, jogador, digital):
        self.ck2, self.jogador = ck2, jogador
        self.logs = os.path.join(ck2, "logs")
        self.saida, self.digital = saida, digital
        self.pos, self.resto, self.zip_em, self.avisos = {}, {}, None, 0
        self.nova_pasta()

    def nova_pasta(self):
        base = os.path.join(self.saida, "%s %s" % (time.strftime("%Y-%m-%d %H%M%S"), self.jogador))
        self.pasta, n = base, 2
        while os.path.exists(self.pasta):
            self.pasta, n = "%s (%d)" % (base, n), n + 1
        os.makedirs(os.path.join(self.pasta, "logs"))
        codigo, total, lista = self.digital
        with open(os.path.join(self.pasta, "mod.txt"), "w", encoding="utf-8") as f:
            f.write("codigo %s\narquivos %d\n\n%s\n" % (codigo, total, lista))
        assinatura = os.path.join(self.ck2, "dlc_signature")
        if os.path.isfile(assinatura):
            shutil.copyfile(assinatura, os.path.join(self.pasta, "dlc_signature"))

    def anotar(self, texto):
        linha = "%s  %s" % (time.strftime("%H:%M:%S"), texto)
        print(linha, flush=True)
        with open(os.path.join(self.pasta, "eventos.txt"), "a", encoding="utf-8") as f:
            f.write(linha + "\n")

    def ler(self):
        nomes = [n for n in os.listdir(self.logs) if n.lower().endswith(".log")]
        tamanhos = {}
        for n in nomes:
            try:
                tamanhos[n] = os.path.getsize(os.path.join(self.logs, n))
            except OSError:
                pass
        # Log menor do que o ja lido: o jogo foi reaberto e zerou os arquivos.
        if any(t < self.pos.get(n, 0) for n, t in tamanhos.items()):
            self.fechar()
            self.pos, self.resto, self.zip_em, self.avisos = {}, {}, None, 0
            self.nova_pasta()
            self.anotar("Jogo reaberto: comecando uma gravacao nova.")
        for n, t in tamanhos.items():
            if t > self.pos.get(n, 0):
                self.copiar(n)
        if self.zip_em and time.time() >= self.zip_em:
            self.zip_em = None
            self.guardar_save()
            self.compactar()

    def copiar(self, nome):
        try:
            with open(os.path.join(self.logs, nome), "rb") as f:
                f.seek(self.pos.get(nome, 0))
                dados = f.read()
        except OSError:
            return  # arquivo ocupado: tenta de novo na proxima leitura
        self.pos[nome] = self.pos.get(nome, 0) + len(dados)
        with open(os.path.join(self.pasta, "logs", nome), "ab") as f:
            f.write(dados)
        linhas = (self.resto.get(nome, b"") + dados).split(b"\n")
        self.resto[nome] = linhas.pop()
        for l in linhas:
            if SINAIS.search(l):
                self.avisos += 1
                if self.avisos <= 20:
                    self.anotar("DESYNC em %s: %s" % (nome, l.decode("cp1252", "replace").strip()[:200]))
                if self.zip_em is None:
                    self.zip_em = time.time() + ESPERA_ZIP

    def guardar_save(self):
        saves = []
        for raiz in (self.ck2, os.path.join(self.ck2, NOME_MOD)):
            d = os.path.join(raiz, "save games")
            if os.path.isdir(d):
                saves += [os.path.join(d, n) for n in os.listdir(d) if n.lower().endswith(".ck2")]
        saves = [s for s in saves if time.time() - os.path.getmtime(s) < IDADE_SAVE]
        if saves:
            s = max(saves, key=os.path.getmtime)
            try:
                shutil.copyfile(s, os.path.join(self.pasta, os.path.basename(s)))
            except OSError as e:
                self.anotar("Nao consegui copiar o save: %s" % e)

    def compactar(self):
        destino = self.pasta + ".zip"
        with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
            for pasta, _, nomes in os.walk(self.pasta):
                for n in nomes:
                    p = os.path.join(pasta, n)
                    z.write(p, os.path.relpath(p, self.pasta))
        self.anotar("Pacote pronto para mandar ao Arthur: %s" % destino)

    def fechar(self):
        if self.avisos:
            if self.zip_em:
                self.guardar_save()
            self.compactar()


def main():
    ck2 = pasta_ck2()
    mod = os.path.join(ck2, "mod", NOME_MOD)
    if not os.path.isdir(mod):
        sys.exit("Nao achei o mod em: %s" % mod)
    try:
        jogador = re.sub(r"[^\w -]", "", input("Seu nome no jogo: ")).strip() or "jogador"
    except EOFError:
        jogador = "jogador"
    print("Conferindo os arquivos do mod...", flush=True)
    digital = impressao_digital(mod)
    print("\nCODIGO DO MOD: %s  (%d arquivos)" % digital[:2])
    print("Todos os jogadores precisam ver o mesmo codigo antes de comecar.\n", flush=True)
    s = Sessao(ck2, os.path.join(ck2, "monitor desync"), jogador, digital)
    s.anotar("Acompanhando o jogo. Deixe esta janela aberta. Ctrl+C encerra.")
    try:
        while True:
            s.ler()
            time.sleep(INTERVALO)
    except KeyboardInterrupt:
        s.ler()
        s.fechar()
        print("Encerrado. Gravacao em: %s" % s.pasta)


if __name__ == "__main__":
    try:
        main()
    except SystemExit as e:
        if e.code:
            print(e.code)
    except Exception as e:
        print("\nERRO: %s" % e)
    if os.name == "nt" and not os.environ.get("MONITOR_SEM_PAUSA"):
        try:
            input("\nAperte Enter para fechar.")
        except EOFError:
            pass
