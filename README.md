# Frogger OpenGL

Jogo 2D inspirado no clássico Frogger, desenvolvido como projeto final da disciplina de Computação Gráfica.

## Tecnologias

- Python 3.14
- PyOpenGL 4.0.0 (`PyOpenGL-accelerate`)
- Pygame-CE 2.5.8 (janela, contexto OpenGL, eventos, tempo e fontes para texturas)
- NumPy 2.5.5

> **Nota:** foi utilizado `pygame-ce` (*Community Edition*) em substituição ao `pygame` original por disponibilizar *wheels* pré-compiladas para Python 3.14, mantendo a mesma API e importação (`import pygame`).

## Ambiente de Desenvolvimento

- Windows com WSL 2 (Ubuntu)
- VS Code com Remote - WSL

## Como configurar (Ubuntu / WSL 2)

```bash
sudo apt update && sudo apt install -y \
    python3-pip python3-venv python3-dev \
    libgl1 libglu1-mesa mesa-utils \
    libsdl2-2.0-0 libsdl2-image-2.0-0 libsdl2-mixer-2.0-0 libsdl2-ttf-2.0-0

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Status do Projeto

Etapa 0 concluída: ambiente WSL 2, dependências, repositório e validação inicial do OpenGL.

## Licença

Este projeto está licenciado sob a [Licença MIT](LICENSE).