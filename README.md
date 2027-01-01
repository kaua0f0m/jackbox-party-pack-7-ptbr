# The Jackbox Party Pack 7 — Tradução PT-BR 🇧🇷

Tradução **não oficial**, feita por IA por **kaua0f0m**, do **The Jackbox Party Pack 7** (versão Steam/PC) para o português do Brasil, com instalador e desinstalador.

> Você precisa ter o jogo original. Este repositório tem só os textos traduzidos: nenhum áudio, imagem ou executável da Jackbox Games. Projeto sem vínculo com a Jackbox Games nem com o jackbox.pt.

## O que está traduzido

| Jogo | Situação |
|---|---|
| **Quiplash 3** | Perguntas, frases de segurança, interface e textos do jogo |
| **The Devils and the Details** | Tarefas, diálogos, episódios e interface |
| **Champ'd Up** | Disputas, categorias e interface |
| **Talking Points** | Apresentações, legendas das imagens dos slides e interface |
| **Blather 'Round** | Senhas, listas de palavras e estruturas de frase (gramática refeita para o português) e interface |
| **Menu do pacote** | Menu principal, menu de pausa e textos gerais |

**Conteúdo abrasileirado:** onde o original dependia de trocadilho em inglês ou de referência americana demais, o item foi trocado por um equivalente brasileiro, sem repetir as referências já usadas na tradução do Party Pack 8. O resto foi traduzido no mesmo tom de humor da Jackbox.

**Limitações:**
- A **voz dos apresentadores continua em inglês**, com **legendas em português** onde o jogo tem legendas.
- Itens novos (abrasileirados) **não têm narração**, porque não existe áudio para eles.
- Imagens com texto embutido **na tela do jogo** continuam em inglês.
- **No controle do celular**, as imagens com texto foram editadas com IA para o português, usando só fontes comuns do Windows, então algumas ficaram menos bonitas que as originais. Duas (os ímãs de geladeira com KIDS e MATH, no Talking Points) não deu para refazer: ficaram em inglês, com um bilhete em português ao lado. O logo do The Devils and the Details fica em inglês, por ser o nome do jogo.

## Instalação

1. Feche o jogo.
2. Escolha **uma** das opções:
   - **Mais fácil:** baixe `Instalar-Traducao-PTBR.exe` na página de [**Releases**](../../releases) e dê dois cliques.
   - **Com Python:** baixe este repositório (**Code → Download ZIP**), extraia e dê dois cliques em `instalar.bat`. Requer [Python 3](https://www.python.org/downloads/).
3. Escolha **1) Instalar**.

O instalador acha o jogo sozinho em todas as bibliotecas da Steam. Se não achar, ele pede o caminho da pasta `The Jackbox Party Pack 7`.

Antes de copiar a tradução, ele guarda os arquivos originais (em inglês) em `The Jackbox Party Pack 7\_backup_ptbr\`. Só são alterados arquivos de texto (`.json`/`.jet`).

> Se aparecer erro de permissão, clique com o botão direito no instalador e escolha **Executar como administrador**.
> O Windows SmartScreen ou o antivírus pode reclamar do `.exe` por ele não ser assinado. Se preferir, use a opção com Python, que tem o código aberto em `instalar.py`.

## Desinstalação (voltar ao inglês)

Rode o instalador de novo e escolha **2) Desinstalar**. Os arquivos originais são restaurados a partir do `_backup_ptbr`, e a pasta de backup é removida.

Outra opção é usar, na Steam, **Propriedades → Arquivos instalados → Verificar integridade dos arquivos**.

> Atualizações do jogo ou a verificação de integridade da Steam podem desfazer a tradução. Nesse caso, é só instalar de novo.

## Celulares (controle) em português

A tela do jogo continua mostrando **jackbox.tv** de propósito. Para ver o **controle no celular em português**, os jogadores devem entrar em:

### 👉 **[kaua0f0m.github.io/kontrolek](https://kaua0f0m.github.io/kontrolek)**

e digitar o código da sala normalmente. Quem entrar pelo jackbox.tv também joga, mas vê o controle em inglês.

## Linha de comando

```
python instalar.py --instalar
python instalar.py --desinstalar
python instalar.py --pasta "D:\SteamLibrary\steamapps\common\The Jackbox Party Pack 7" --instalar
```

O `.exe` aceita as mesmas opções.

## Estrutura

- `files/`: arquivos traduzidos, na mesma estrutura de pastas do jogo
- `instalar.py`: instalador/desinstalador
- `instalar.bat`: atalho que roda o `instalar.py`
