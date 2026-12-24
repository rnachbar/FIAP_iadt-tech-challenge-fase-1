# Instruções para agentes

Projeto de classificação de doença cardíaca (Tech Challenge Fase 1, Pós Tech IA para DEVs). Leia o [README.md](README.md) e a pasta [docs/](docs/) antes de começar.

## Como trabalhar

- Antes de fazer algo grande, descreva o plano e espere a confirmação.
- Em caso de dúvida, pergunte em vez de assumir.
- Documentação e comentários em português; nomes de código em inglês.
- Mantenha o README atualizado a cada mudança de estrutura, em especial a árvore de arquivos.

## Segurança dos arquivos

- Nunca delete, sobrescreva ou mova arquivos sem pedir permissão antes. Mostre o que será afetado.
- Não use comandos destrutivos: `rm -rf`, `git reset --hard`, `git clean`, `git checkout` ou `git restore` que descarte alterações, `git push --force`, `git branch -D`, nem apague histórico.
- Não comite segredos, chaves de API ou arquivos `.env`. Se precisar de variáveis, use o `.env.example`.

## Dados e modelagem

- Nunca altere `data/raw`: os dados originais são somente leitura.
- Dados tratados são gerados por código, em `data/processed`, e ficam fora do git.
- Evite vazamento de dados: todo pré-processamento é aprendido só no treino, dentro de um `Pipeline` do scikit-learn.
- Defina a semente aleatória (`random_state`) para reprodutibilidade.

## Dependências

- Não instale pacotes novos sem avisar.
- Mantenha o `requirements.txt` atualizado e com versões fixadas.

## Fluxo de git

- `main` e `dev` são protegidas e só aceitam alterações via Pull Request.
- Nunca faça commit nem push direto em `main` ou `dev`, nem push direto em `release/*`.
- Toda implementação começa em uma branch nova, criada a partir da release mais recente em andamento (ex.: `release/v1.0.0`). Se não houver release em andamento, ela sai da `main`.
- Nome da branch em inglês, minúsculas e com hífen, com prefixo `feature/`, `bugfix/`, `release/` ou `refactor/` (ex.: `feature/initial-setup`).
- Integração, sempre por Pull Request: branch de trabalho → `release/*` → `dev` → `main`.
- Mensagens de commit e títulos de PR em inglês, no padrão Conventional Commits: `type: short description` ou `type(scope): short description`. Tipos: `feat`, `fix`, `docs`, `chore`, `ci`, `build`, `refactor`, `test` e `style`.
- Commits pequenos e atômicos, uma mudança lógica por commit. Comite ao fim de cada implementação, sem acumular tudo para o final.
- Não adicione linha `Co-Authored-By` nem qualquer atribuição automática de ferramenta em commits ou PRs.

## Comandos

```bash
docker compose up --build                                    # Jupyter em http://localhost:8888
docker compose run --rm app python -m src.check_environment  # confere o ambiente
docker compose run --rm app pytest                           # testes
```
