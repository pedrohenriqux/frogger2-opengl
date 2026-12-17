# Frogger Paraguaio

Jogo 2D inspirado no clássico *Frogger*, desenvolvido em Python e OpenGL como projeto final da disciplina de Computação Gráfica.

## Funcionalidades

- Tela inicial animada sobre o cenário com tráfego ao fundo
- Movimentação em 4 direções com animação de pulo (interpolação linear + arco parabólico)
- 8 faixas de tráfego com carros e caminhões de tamanhos, sentidos e velocidades variados
- Aumento gradual de velocidade a cada travessia concluída (`1.0x`, `1.2x`, `1.4x`)
- Sombras projetadas com transparência alfa sob o personagem e os veículos
- Detecção de colisão AABB com ajuste fino de *hitbox* e feedback visual de impacto
- Sistema de 3 vidas, pontuação por avanço e chegada, meta de 3 travessias e recorde na sessão
- Telas de vitória e derrota com reinício imediato e atalho de saída

## Tecnologias

- **Python 3** (ambiente de desenvolvimento validado com Python 3.14.4)
- **PyOpenGL 4.0.0** (`PyOpenGL-accelerate 4.0.0`, opcional) — renderização gráfica 2D direta
- **Pygame-CE 2.5.8** (SDL 2.32.10) — janela, contexto OpenGL, eventos, controle de tempo e rasterização de fontes em memória para texturas
- **NumPy 2.5.5** — dependência auxiliar para manipulação numérica/buffers

> **Nota:** utilizou-se `pygame-ce` (*Community Edition*) por disponibilizar *wheels* pré-compiladas para Python 3.14, mantendo a mesma API e importação (`import pygame`). Evite instalar `pygame` e `pygame-ce` no mesmo ambiente virtual.

## Arquitetura do Projeto

```text
frogger2-opengl/
├── src/
│   ├── __init__.py
│   ├── config.py        # Constantes de janela, grid, regras, estados e paleta RGB
│   ├── renderer.py      # Setup OpenGL, projeção ortográfica, primitivas e texturas 2D
│   ├── player.py        # Entidade do sapo, rotação direcional, pulo interpolado e sombra
│   ├── obstacles.py     # Faixas de tráfego, veículos com reflexão em X e reciclagem modular
│   ├── collision.py     # Detecção de colisão AABB e verificação da linha de chegada
│   ├── ui.py            # Cache de texturas de texto, HUD e telas de menu/vitória/derrota
│   └── game.py          # Máquina de estados, regras de pontuação/vidas e loop lógico
├── main.py              # Ponto de entrada e inicialização da janela/contexto OpenGL
├── requirements.txt     # Dependências congeladas
├── .gitignore
├── LICENSE              # Licença MIT
└── README.md
```

## Conceitos de Computação Gráfica Aplicados

- **Projeção ortográfica 2D (`glOrtho`):** mapeamento direto do espaço do mundo (`800×600`) em pixels com origem no canto superior esquerdo, alinhando o grid lógico (`16×12` células de `50px`) às *hitboxes*.
- **Primitivas geométricas:** composição de cenário, entidades e painéis com `GL_QUADS`, `GL_LINES` e `GL_LINE_LOOP`.
- **Pilha de matrizes e transformações afins (`glPushMatrix`, `glTranslatef`, `glRotatef`, `glScalef`, `glPopMatrix`):**
  - Personagem desenhado no espaço local, transladado até a célula atual, rotacionado conforme a direção e escalado durante o salto.
  - Veículos desenhados em orientação única (`+X`) e refletidos horizontalmente com `glScalef(direction, 1, 1)`.
- **Animação por interpolação linear (LERP):** deslocamento suave do personagem entre células com curva parabólica `4t(1 - t)` para elevação, escala e redução da sombra.
- **Double buffering:** alternância de buffers (`DOUBLEBUF`) para evitar cintilação (*flicker*).
- **Alpha blending (`GL_BLEND`):** transparência para sombras projetadas, sobreposições de menu/fim de jogo e textos suavizados.
- **Mapeamento de texturas 2D (`GL_TEXTURE_2D`):** rasterização sob demanda de strings em superfícies RGBA enviadas à GPU via `glTexImage2D`, com cache e liberação explícita (`glDeleteTextures`).
- **Independência de taxa de quadros (`delta_time`):** movimento proporcional ao tempo entre frames com limite superior (`0.05s`) contra saltos em pausas da janela.
- **Detecção de colisão AABB:** sobreposição de caixas alinhadas aos eixos com margem interna (`PLAYER_HITBOX_PADDING`) para colisões mais justas.

## Controles

| Ação | Tecla(s) |
| --- | --- |
| Iniciar / Jogar novamente | `Enter` ou `Espaço` |
| Mover personagem | `Setas` ou `W` `A` `S` `D` |
| Reiniciar partida | `R` |
| Sair do jogo | `ESC` |

## Como Instalar e Executar

### Pré-requisitos gerais

- **Git** instalado (ou download manual do ZIP do repositório).
- **Python 3** instalado (o projeto foi validado no **Python 3.14.4**; caso utilize outra versão do Python 3 e o `pip install -r requirements.txt` falhe por incompatibilidade de *wheel* fixada, veja a seção **Solução de Problemas**).
- Driver gráfico com suporte a OpenGL.

### 1. Clonar o repositório

No terminal do seu sistema (PowerShell, CMD, Bash ou Zsh):

```bash
git clone https://github.com/pedrohenriqux/frogger2-opengl.git
cd frogger2-opengl
```

Ou, se usa SSH:

```bash
git clone git@github.com:pedrohenriqux/frogger2-opengl.git
cd frogger2-opengl
```

---

### Windows

Certifique-se de instalar o Python pelo site oficial marcando a opção **Add python.exe to PATH**.

**PowerShell:**

```powershell
# 1. Criar e ativar o ambiente virtual
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Instalar as dependências
python -m pip install --upgrade pip
pip install -r requirements.txt

# 3. Executar o jogo
python main.py
```

*(Se o comando `python` não for reconhecido, tente `py` em vez de `python`.)*

**Alternativa pelo Prompt de Comando (CMD):**

```bat
python -m venv .venv
.\.venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
python main.py
```

---

### Linux (Ubuntu / Debian e WSL 2)

No Ubuntu, Debian ou WSL 2 (Ubuntu), instale antes as bibliotecas de sistema do OpenGL, GLU e SDL2 e o suporte a `venv`:

```bash
# 1. Instalar dependências de sistema
sudo apt update && sudo apt install -y \
    git \
    python3-pip \
    python3-venv \
    python3-dev \
    libgl1 \
    libglu1-mesa \
    mesa-utils \
    libsdl2-2.0-0 \
    libsdl2-image-2.0-0 \
    libsdl2-mixer-2.0-0 \
    libsdl2-ttf-2.0-0

# 2. Criar e ativar o ambiente virtual
python3 -m venv .venv
source .venv/bin/activate

# 3. Instalar as dependências Python
python -m pip install --upgrade pip
pip install -r requirements.txt

# 4. Executar o jogo
python main.py
```

> **Outras distribuições Linux:** instale Python 3 (com suporte a `venv` e `pip`), Mesa/OpenGL, GLU e as bibliotecas *runtime* da SDL2 (`SDL2`, `SDL2_image`, `SDL2_mixer`, `SDL2_ttf`) pelo gerenciador de pacotes da sua distribuição e siga a partir do passo 2.

> **WSL 2:** recomenda-se manter o repositório dentro do sistema de arquivos Linux (ex.: `~/Projects/frogger2-opengl`) em vez de `/mnt/c/...` para evitar lentidão de I/O no ambiente virtual e no Git.

---

### macOS

Instale o Python 3 (pelo site oficial ou via Homebrew com `brew install python`). Caso precise compilar algum pacote auxiliar em C, instale também as *Command Line Tools* com `xcode-select --install`.

```bash
# 1. Criar e ativar o ambiente virtual
python3 -m venv .venv
source .venv/bin/activate

# 2. Instalar as dependências Python
python -m pip install --upgrade pip
pip install -r requirements.txt

# 3. Executar o jogo
python main.py
```

> **Nota sobre OpenGL no macOS:** a Apple marca o OpenGL como obsoleto (*deprecated*), mas o contexto de compatibilidade padrão criado pela SDL2/`pygame-ce` costuma manter o suporte às chamadas 2D utilizadas neste projeto. Eventuais avisos no terminal geralmente não impedem a execução.

---

## Solução de Problemas

- **Falha ao instalar `PyOpenGL-accelerate` ou conflito de versão no `requirements.txt`:** o acelerador é opcional e as versões fixadas refletem o ambiente Python 3.14. Se ocorrer erro em outra versão do Python ou arquitetura, instale as dependências principais diretamente:
  ```bash
  pip install PyOpenGL pygame-ce numpy
  ```
- **PowerShell bloqueia a execução de `Activate.ps1` (Windows):** autorize scripts locais para o seu usuário e tente ativar novamente (ou use o CMD):
  ```powershell
  Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
  ```
- **`ModuleNotFoundError: No module named 'src'`:** execute `python main.py` sempre a partir da **raiz** do projeto (`frogger2-opengl/`), e não de dentro da pasta `src/`.
- **Janela não abre ou renderiza por software no WSL 2:** teste forçar o driver X11 e/ou a ponte Direct3D 12 do Mesa:
  ```bash
  SDL_VIDEODRIVER=x11 python main.py
  GALLIUM_DRIVER=d3d12 python main.py
  ```
- **Erro de execução no macOS/Linux com `python`:** fora do ambiente virtual ativado, utilize `python3`.

## Licença

Este projeto está licenciado sob a [Licença MIT](LICENSE).