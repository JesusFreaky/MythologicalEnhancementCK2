# -*- coding: utf-8 -*-
"""Atualizador do Mythological Enhancement - CleanSlate.

Compara a pasta do mod no seu PC com a versao publicada no GitHub e baixa
somente os arquivos que mudaram. Confere o conteudo de todos os arquivos a cada
execucao, porque no multiplayer todos precisam ter o mod identico. O que estiver
sobrando na pasta do mod vai para uma pasta de backup. Python 3.8+ sem dependencias.

Uso: coloque o atualizador na pasta "mod" do CK2 e rode. Ou informe a pasta:
    atualizar_mod.py "C:/Users/Voce/Documents/Paradox Interactive/Crusader Kings II/mod"
"""
import hashlib, http.client, json, os, shutil, sys, threading, time, urllib.parse, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed

DONO, REPO, RAMO = "jesusfreaky", "mythologicalenhancementck2", "main"
PASTA_NO_REPO = "mod/Mythological Enhancement - CleanSlate"   # conteudo do mod
DESCRITOR_NO_REPO = "mod/Mythological Enhancement - CleanSlate.mod"  # vai para a pasta mod do CK2
NOME_PASTA = "Mythological Enhancement - CleanSlate"
MANIFESTO = ".atualizador_manifesto.json"
API = "https://api.github.com/repos/%s/%s" % (DONO, REPO)
RAW = "https://raw.githubusercontent.com/%s/%s" % (DONO, REPO)
LIMITE_AVULSOS = 400  # acima disso, um pacote unico e bem mais rapido que arquivo por arquivo
UA = {"User-Agent": "me-ck2-atualizador", "Accept": "application/vnd.github+json"}


def baixar(url, tentativas=4):
    for t in range(tentativas):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return r.read()
        except Exception as e:
            if getattr(e, "code", None) in (403, 404) or t == tentativas - 1:
                raise
            time.sleep(2 ** t)


_local = threading.local()


def baixar_avulso(caminho):
    """Baixa um arquivo reaproveitando a conexao, em vez de abrir uma por arquivo."""
    try:
        if getattr(_local, "con", None) is None:
            _local.con = http.client.HTTPSConnection("raw.githubusercontent.com", timeout=60)
        _local.con.request("GET", "/%s/%s/%s" % (DONO, REPO, caminho), headers={"User-Agent": UA["User-Agent"]})
        r = _local.con.getresponse()
        dados = r.read()
        if r.status == 200:
            return dados
    except (OSError, http.client.HTTPException):
        pass
    if getattr(_local, "con", None) is not None:
        _local.con.close()
        _local.con = None
    return baixar("%s/%s" % (RAW, caminho))


def sha_blob(caminho):
    """SHA-1 no formato do git (o mesmo que o GitHub mostra para cada arquivo)."""
    h = hashlib.sha1()
    h.update(b"blob %d\0" % os.path.getsize(caminho))
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def pasta_mod_ck2():
    if len(sys.argv) > 1:
        return os.path.abspath(sys.argv[1])
    aqui = os.path.dirname(os.path.abspath(sys.executable if getattr(sys, "frozen", False) else __file__))
    if os.path.basename(aqui).lower() == "mod":
        return aqui
    casa = os.path.expanduser("~")
    for docs in (os.path.join(casa, "Documents"), os.path.join(casa, "OneDrive", "Documents"),
                 os.path.join(casa, "OneDrive", "Documentos"), os.path.join(casa, "Documentos")):
        p = os.path.join(docs, "Paradox Interactive", "Crusader Kings II", "mod")
        if os.path.isdir(p):
            return p
    return aqui


def gravar(destino, dados):
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    tmp = destino + ".baixando"
    with open(tmp, "wb") as f:
        f.write(dados)
    os.replace(tmp, destino)


def baixar_pacote(commit, destino, tentativas=3):
    url = "https://codeload.github.com/%s/%s/zip/%s" % (DONO, REPO, commit)
    for t in range(tentativas):
        try:
            lido, aviso = 0, time.time()
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r, open(destino, "wb") as f:
                for bloco in iter(lambda: r.read(1 << 20), b""):
                    f.write(bloco)
                    lido += len(bloco)
                    if time.time() - aviso >= 2:
                        aviso = time.time()
                        print("  %d MB baixados" % (lido >> 20), flush=True)
            if not zipfile.is_zipfile(destino):
                raise RuntimeError("pacote incompleto")
            return
        except Exception:
            if t == tentativas - 1:
                raise
            print("  a conexao caiu, tentando de novo...")
            time.sleep(2 ** t)


def via_zip(commit, alvo, prefixo, remoto=None, faltam=None):
    """Baixa o pacote inteiro de uma vez e grava so o que falta.

    Sem "remoto" (API do GitHub limitada), o proprio pacote diz quais sao os arquivos.
    """
    print("Baixando o pacote completo (cerca de 200 MB)...", flush=True)
    tmp = os.path.join(os.path.dirname(alvo), "atualizador_pacote.tmp")
    querem = None if faltam is None else set(faltam)
    arquivos = {}
    try:
        baixar_pacote(commit, tmp)
        print("Gravando os arquivos...", flush=True)
        with zipfile.ZipFile(tmp) as z:
            for info in z.infolist():
                rel = info.filename.split("/", 1)[1] if "/" in info.filename else ""
                if info.is_dir() or not (rel.startswith(prefixo) or rel == DESCRITOR_NO_REPO):
                    continue
                if rel == DESCRITOR_NO_REPO:
                    gravar(os.path.join(os.path.dirname(alvo), os.path.basename(rel)), z.read(info))
                    continue
                local = rel[len(prefixo):]
                if querem is not None and local not in querem:
                    continue
                dados = z.read(info)
                sha = hashlib.sha1(b"blob %d\0" % len(dados) + dados).hexdigest()
                if remoto is not None and sha != remoto[local]:
                    raise RuntimeError("arquivo corrompido no pacote: " + local)
                arquivos[local] = sha
                destino = os.path.join(alvo, *local.split("/"))
                if not (querem is None and os.path.isfile(destino) and sha_blob(destino) == sha):
                    gravar(destino, dados)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)
    if querem is not None and querem - set(arquivos):
        raise RuntimeError("o pacote veio sem %d arquivos" % len(querem - set(arquivos)))
    return arquivos if remoto is None else remoto


def guardar_sobras(base, alvo, novos):
    """Tira da pasta do mod tudo que nao faz parte da versao publicada.

    O jogo le qualquer arquivo que estiver ali, entao uma sobra de versao antiga
    deixa o mod diferente do dos outros jogadores. Nada e apagado: vai para o backup.
    """
    esperados = {os.path.normcase(os.path.join(*rel.split("/"))) for rel in novos}
    esperados.add(os.path.normcase(MANIFESTO))
    sobras = []
    for pasta, _, nomes in os.walk(alvo):
        for nome in nomes:
            rel = os.path.relpath(os.path.join(pasta, nome), alvo)
            if os.path.normcase(rel) not in esperados:
                sobras.append(rel)
    if not sobras:
        return
    backup = os.path.join(base, NOME_PASTA + " - sobras", time.strftime("%Y-%m-%d %H%M%S"))
    for rel in sobras:
        destino = os.path.join(backup, rel)
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        shutil.move(os.path.join(alvo, rel), destino)
    print("%d arquivos que nao sao desta versao foram movidos para: %s" % (len(sobras), backup))


def main():
    base = pasta_mod_ck2()
    alvo = os.path.join(base, NOME_PASTA)
    print("Pasta do mod: %s" % alvo)
    os.makedirs(alvo, exist_ok=True)
    caminho_manifesto = os.path.join(alvo, MANIFESTO)
    antigo = {}
    if os.path.exists(caminho_manifesto):
        with open(caminho_manifesto, encoding="utf-8") as f:
            antigo = json.load(f)

    commit = json.loads(baixar(API + "/commits/" + RAMO))["sha"]
    prefixo = PASTA_NO_REPO.strip("/") + "/" if PASTA_NO_REPO.strip("/") else ""
    mesma_versao = antigo.get("commit") == commit and antigo.get("arquivos")
    try:
        arvore = json.loads(baixar(API + "/git/trees/%s?recursive=1" % commit))
        if arvore.get("truncated"):
            raise RuntimeError("arvore truncada")
        remoto = {i["path"][len(prefixo):]: i["sha"] for i in arvore["tree"]
                  if i["type"] == "blob" and i["path"].startswith(prefixo)}
        descritor = any(i["path"] == DESCRITOR_NO_REPO for i in arvore["tree"])
    except Exception:
        # API limitada: na mesma versao, o manifesto ja diz o hash certo de cada arquivo.
        remoto, descritor = (antigo["arquivos"], True) if mesma_versao else (None, False)
    if not remoto:
        novos = via_zip(commit, alvo, prefixo)
    else:
        print("Conferindo %d arquivos..." % len(remoto))
        faltam = []
        for rel, sha in remoto.items():
            p = os.path.join(alvo, *rel.split("/"))
            if not (os.path.isfile(p) and sha_blob(p) == sha):
                faltam.append(rel)
        print("%d arquivos para baixar." % len(faltam))

        def um(rel):
            dados = baixar_avulso("%s/%s" % (commit, urllib.parse.quote(prefixo + rel)))
            if hashlib.sha1(b"blob %d\0" % len(dados) + dados).hexdigest() != remoto[rel]:
                raise RuntimeError("arquivo corrompido no download: " + rel)
            gravar(os.path.join(alvo, *rel.split("/")), dados)

        if len(faltam) > LIMITE_AVULSOS:
            via_zip(commit, alvo, prefixo, remoto, faltam)
        else:
            with ThreadPoolExecutor(16) as ex:
                for n, fut in enumerate(as_completed([ex.submit(um, r) for r in faltam]), 1):
                    fut.result()
                    if n % 25 == 0 or n == len(faltam):
                        print("  %d/%d" % (n, len(faltam)), flush=True)
        novos = remoto
        if descritor:
            gravar(os.path.join(base, os.path.basename(DESCRITOR_NO_REPO)),
                   baixar("%s/%s/%s" % (RAW, commit, urllib.parse.quote(DESCRITOR_NO_REPO))))

    guardar_sobras(base, alvo, novos)
    with open(caminho_manifesto, "w", encoding="utf-8") as f:
        json.dump({"commit": commit, "arquivos": novos}, f)
    print("Pronto! %d arquivos conferidos. Versao do mod: %s" % (len(novos), commit[:7]))
    print("No multiplayer, todos precisam ver essa mesma versao aqui antes de jogar.")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("\nERRO: %s" % e)
        print("Nada foi apagado. Tente de novo mais tarde ou avise o Arthur.")
    if os.name == "nt" and not os.environ.get("ATUALIZADOR_SEM_PAUSA"):
        input("\nAperte Enter para fechar.")
