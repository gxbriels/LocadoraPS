# Usamos uma imagem oficial do Python como base.
# A tag '-slim' significa que é uma versão mais leve.
FROM python:3.9-slim

# Define variáveis de ambiente para garantir que os logs do Python apareçam imediatamente.
ENV PYTHONUNBUFFERED 1

# Define o diretório de trabalho dentro do container.
# Todos os comandos a seguir serão executados a partir daqui.
WORKDIR /app

# Copia o arquivo de dependências PRIMEIRO.
# Isso aproveita o cache do Docker. Se não mudarmos as dependências, ele não reinstala tudo.
COPY requirements.txt .

# Instala as dependências listadas no requirements.txt.
RUN pip install -r requirements.txt

# Copia todo o resto do código do projeto para dentro do container.
COPY . .

# O comando que será executado quando o container iniciar.
# Ele inicia o servidor de desenvolvimento do Django.
# Usamos 0.0.0.0 para que o servidor seja acessível de fora do container.
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]