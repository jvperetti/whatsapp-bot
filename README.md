# 🤖 ROBO ZAP

Bot para WhatsApp desenvolvido com **Python**, **WAHA** (WhatsApp HTTP API) e **OpenAI**. Este projeto é um **protótipo inicial** que utiliza Docker Compose para orquestração, integração com a API da OpenAI para inteligência artificial e protege variáveis sensíveis usando o arquivo `.env`.

---

## ✨ Funcionalidades

* Integração com WhatsApp via WAHA.
* Respostas inteligentes utilizando a API da OpenAI.
* Fácil configuração e execução via Docker Compose.

---

## 🚀 Tecnologias Utilizadas

* **Python**: Linguagem de programação principal.
* **WAHA (WhatsApp HTTP API)**: API para gerenciar mensagens e interações no WhatsApp.
* **Docker & Docker Compose**: Para empacotar e orquestrar os serviços da aplicação, garantindo um ambiente consistente.
* **OpenAI API**: Para processamento de linguagem natural e geração de respostas inteligentes.

---

## 🛠️ Como Configurar e Rodar

Siga os passos abaixo para colocar o Robo Zap em funcionamento:

### Pré-requisitos

Certifique-se de ter as seguintes ferramentas instaladas em sua máquina:

* **Docker Desktop**: Inclui Docker Engine e Docker Compose. Baixe em [docker.com/products/docker-desktop](https://www.docker.com/products/docker-desktop/).
* Uma **chave de API da OpenAI**: Você pode obtê-la no [site da OpenAI](https://platform.openai.com/api-keys).

### 1. Estrutura do Projeto

Certifique-se de que a estrutura do seu projeto seja similar a esta (se aplica apenas aos arquivos principais):

.
├── .env.example       # Exemplo do arquivo de variáveis de ambiente
├── docker-compose.yml # Configuração dos serviços Docker
├── main.py            # Seu código principal do bot (ou outro nome, se for o caso)
└── ...                # Outros arquivos do seu projeto Python


### 2. Configuração das Variáveis de Ambiente

Crie um arquivo chamado **`.env`** na raiz do projeto (na mesma pasta do `docker-compose.yml`) e adicione as seguintes variáveis.

**Importante**: Para sua segurança, nunca compartilhe seu arquivo `.env` publicamente. Ele já está configurado no `.gitignore` e não será enviado para o GitHub.

```env
# Sua chave da API da OpenAI
OPENAI_API_KEY=sk-sua_chave_aqui

# URL do serviço WAHA (geralmente é esta ao rodar com Docker Compose)
WAHA_URL=http://localhost:3000

# Adicione outras variáveis que seu projeto precise
# EX: OUTRA_VARIAVEL=valor
3. Executando o Projeto
Com o Docker Desktop aberto e o arquivo .env configurado, navegue até a pasta raiz do seu projeto no terminal e execute o seguinte comando:

Bash

docker-compose up --build
O comando docker-compose up irá construir (se necessário) e iniciar os contêineres definidos no docker-compose.yml.

A flag --build garante que as imagens Docker sejam reconstruídas, o que é útil se você fez alterações no código ou nas dependências.

🚧 Status do Projeto
Este é um protótipo funcional em desenvolvimento inicial. As principais características já estão operacionais, com foco em:

Segurança: Segredos mantidos com segurança via .env.

Portabilidade: Dependências dockerizadas para fácil replicação em qualquer ambiente.

📄 Licença
Este projeto está sob a licença MIT.

🧑‍💻 Autor
João Victor Peretti – @jvperetti