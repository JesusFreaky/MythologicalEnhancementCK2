# Mythological Enhancement — CK2

Mythos Enhanced for Crusader Kings II: modpack de fantasia medieval mantido por JesusFreaky (Arthur), combinando Mythos com outros projetos da comunidade.

**Baseline designada:** 0.1.0 — modpack original, sem mudanças de gameplay. Esta referência não implica estabilidade comprovada em jogo.

## Escopo

- Raças e criaturas sobrenaturais, magia, religiões, sociedades, linhagens, governos e decisões próprias.
- Duelos convencionais, guildas e ordens de cavalaria, desafios sobrenaturais, tropas especiais, comércio, artefatos e traços.
- Vanilla Enhancement como referência técnica para melhorias futuras, sem substituição indiscriminada dos sistemas de Mythos.

## Estrutura

```
mod/
  Mythological Enhancement.mod  # descritor externo de instalação (auxiliar)
  Mythological Enhancement/     # árvore original extraída, sem conversão de arquivos
    common/ decisions/ events/ gfx/ history/ interface/ localisation/ map/
    descriptor.mod
    mythplus.jpg
BASELINE_MANIFEST.json          # hashes SHA-256 dos arquivos originais, após importação
```

## Instalação (checkout completo)

1. Use uma instalação legítima de Crusader Kings II e faça backup de saves e mods.
2. Se `mod/Mythological Enhancement/` ainda não estiver no checkout, conclua a importação da baseline primeiro; a documentação isolada não é um mod jogável.
3. Copie a pasta `Mythological Enhancement` e o arquivo `Mythological Enhancement.mod`, ambos dentro de `mod/`, para `Documents/Paradox Interactive/Crusader Kings II/mod/`.
4. Ative Mythological Enhancement no launcher. Não ative simultaneamente outros overhauls que sobrescrevam os mesmos arquivos.
5. Registre a versão do jogo, DLCs e checksum antes de testar.

O descritor auxiliar utiliza uma pasta extraída; o `descriptor.mod` original permanece intacto. Compatibilidade com a versão do CK2, DLCs e funcionamento em jogo ainda precisa ser validada.

## Desenvolvimento

- `main`: referência estável/versionada; nenhuma alteração experimental direta.
- `develop`: integração de correções revisadas.
- `fix/*` e `feature/*`: alterações de escopo isolado, via pull request.
- `v0.1.0`: tag reservada ao commit da baseline completa original; não marcar apenas documentação.

Consulte [Roadmap](ROADMAP.md), [changelog](CHANGELOG.md), [problemas conhecidos](KNOWN_ISSUES.md), [testes](TESTING.md), [sistemas](SYSTEMS.md), [créditos](CREDITS.md) e [diretrizes](AGENTS.md).

A referência vanilla CK2 e o Vanilla Enhancement permanecem fora do GitHub. A publicação deste modpack foi confirmada pelo mantenedor; não se concede automaticamente licença sobre contribuições de terceiros.
