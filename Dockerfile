FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# UID/GID do usuário do container. No Linux/WSL, devem ser iguais aos do host
# para que os arquivos criados nos volumes tenham o dono certo.
ARG APP_UID=1000
ARG APP_GID=1000
RUN groupadd --non-unique --gid "${APP_GID}" app \
    && useradd --non-unique --uid "${APP_UID}" --gid app --create-home app

WORKDIR /app

# Dependências em camada própria: só reinstala quando requirements.txt muda
COPY requirements.txt .
RUN pip install --no-cache-dir --disable-pip-version-check -r requirements.txt

COPY --chown=app:app . .

USER app

EXPOSE 8888

# Sem token porque o docker-compose publica a porta só em 127.0.0.1
CMD ["jupyter", "lab", "--ip=0.0.0.0", "--port=8888", "--no-browser", "--IdentityProvider.token="]
