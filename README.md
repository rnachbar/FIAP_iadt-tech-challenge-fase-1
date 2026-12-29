# FIAP PosTech IA para Devs - Repositório para o Tech Challenge Fase 1

Sistema de apoio ao diagnóstico de doença cardíaca com Machine Learning. A partir de dados clínicos e de exames, o modelo classifica se a pessoa tem ou não a doença. **O modelo é só apoio: o médico sempre tem a palavra final.**

> **Situação atual:** etapas 1 (estrutura, Docker e documentação) e 2 (exploração dos dados) concluídas. O pré-processamento e os modelos ainda não foram implementados.

## Execução rápida

Com o [Docker Desktop](https://www.docker.com/products/docker-desktop/) aberto (ou o Docker Engine com o plugin Compose), rode na raiz do projeto:

```bash
docker compose up --build
```

Depois, abra <http://localhost:8888>. O comando é o mesmo no Windows, WSL, Linux e macOS. A primeira execução baixa as dependências e demora mais.

## Base de dados

- **Fonte:** [Heart Failure Prediction Dataset](https://www.kaggle.com/datasets/fedesoriano/heart-failure-prediction) (Kaggle, fedesoriano), já incluída em `data/raw/heart.csv`.
- **Tamanho:** 918 linhas e 11 variáveis.
- **Alvo:** `HeartDisease`, com 508 pessoas com doença e 410 sem.

A base tem ausentes disfarçados, como colesterol igual a 0 em 172 linhas. Os detalhes estão em [docs/dados.md](docs/dados.md).

## Estrutura do repositório

```
.
├── .dockerignore
├── .env.example                  # variáveis opcionais (porta e usuário)
├── .gitattributes
├── .gitignore
├── AGENTS.md                     # instruções para agentes de IA
├── CLAUDE.md                     # aponta para o AGENTS.md
├── Dockerfile
├── LICENSE
├── README.md
├── docker-compose.yml
├── requirements.txt              # dependências com versões fixadas
├── data/
│   ├── processed/                # dados tratados, fora do git
│   │   └── .gitkeep
│   └── raw/
│       └── heart.csv             # base original, somente leitura
├── docs/
│   ├── contexto.md               # contexto do problema
│   ├── dados.md                  # dicionário e achados dos dados
│   ├── decisoes.md               # decisões tomadas e em aberto
│   ├── enunciado.md              # resumo do enunciado
│   └── tech_challenge_fase_1.pdf # enunciado original
├── notebooks/
│   ├── 00_ambiente.ipynb         # verificação do ambiente
│   └── 01_exploracao.ipynb       # exploração dos dados
├── reports/
│   ├── analise-exploratoria.pdf  # primeira análise dos dados
│   └── figures/                  # gráficos gerados
│       └── .gitkeep
├── src/
│   ├── __init__.py
│   └── check_environment.py      # confere bibliotecas e dados
└── tests/
    ├── __init__.py
    └── test_environment.py
```

Atualize esta árvore sempre que criar, mover ou remover arquivos.

## Como executar

### Com Docker

| O que fazer | Comando |
| --- | --- |
| Subir o Jupyter | `docker compose up --build` |
| Conferir o ambiente | `docker compose run --rm app python -m src.check_environment` |
| Rodar os testes | `docker compose run --rm app pytest` |
| Parar e remover o container | `docker compose down` |

A pasta do projeto é montada no container: o que você edita na sua máquina aparece lá, e o que é salvo no Jupyter fica na sua máquina. A pasta `data/raw` é montada em somente leitura.

**Se algo der errado:**

- **Porta 8888 em uso:** copie `.env.example` para `.env` e mude `JUPYTER_PORT`.
- **Erro de permissão no Linux ou WSL:** copie `.env.example` para `.env`, preencha `APP_UID` e `APP_GID` com os valores de `id -u` e `id -g`, e rode de novo com `--build`.

### Sem Docker

Requer Python 3.12.

Linux, WSL ou macOS:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m src.check_environment
jupyter lab
```

Windows (PowerShell):

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m src.check_environment
jupyter lab
```

### Como rodar o notebook

1. Suba o Jupyter com um dos métodos acima. Sem Docker, use o endereço com token mostrado no terminal.
2. Na barra lateral, abra `notebooks/00_ambiente.ipynb`.
3. No menu, clique em **Run > Run All Cells**. A primeira célula deve terminar com "Ambiente pronto.".

## Fluxo de branches e commits

As branches fixas são `main` e `dev`. Nunca faça commit direto nelas.

1. Crie uma branch a partir da `dev` atualizada.
2. Integre a sua branch na `dev` por Pull Request ou merge.
3. Para levar as mudanças à `main`, abra um Pull Request da `dev`. A `main` não recebe alterações de outra forma.

```
feature/initial-setup → dev → main
```

**Branches:** nome em inglês, em minúsculas e com hífen, com prefixo `feature/`, `bugfix/` ou `refactor/`.

**Commits e títulos de PR:** em inglês, no padrão [Conventional Commits](https://www.conventionalcommits.org/): `type: short description` ou `type(scope): short description`. Os tipos são `feat`, `fix`, `docs`, `chore`, `ci`, `build`, `refactor`, `test` e `style`. Exemplos:

- `feat: add data loading module`
- `chore: pin dependency versions`
- `ci: add lint workflow`
- `docs: describe dataset issues`

Faça commits pequenos, com uma mudança lógica em cada um.

## O que falta fazer

| Etapa | Entrega | Responsável | Situação |
| --- | --- | --- | --- |
| 1 | Estrutura, Docker e documentação | | Concluída |
| 2 | Exploração: estatísticas, gráficos, correlação e discussão | Jaqui | Concluída |
| 3 | Limpeza, pipeline de pré-processamento e separação entre treino, validação e teste | | A fazer |
| 4 | Treino e comparação de dois ou mais modelos | | A fazer |
| 5 | Avaliação com accuracy, recall e F1, e escolha da métrica | | A fazer |
| 6 | Interpretação com feature importance e SHAP | | A fazer |
| 7 | Discussão crítica e relatório técnico em PDF | | A fazer |
| 8 | Vídeo de até 15 minutos com o sistema em execução | | A fazer |

## Documentação

- [Contexto do problema](docs/contexto.md)
- [Resumo do enunciado](docs/enunciado.md)
- [Decisões tomadas](docs/decisoes.md)
- [Dados e achados](docs/dados.md)

## Uso de ferramentas de IA

Agentes de IA foram utilizados para auxiliar no desenvolvimento e otimizar o tempo do grupo. As decisões e a revisão final são do grupo.

## Licença

Consulte o arquivo [LICENSE](LICENSE).
