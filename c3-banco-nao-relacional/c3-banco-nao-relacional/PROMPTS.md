# Registro de Uso de Inteligência Artificial (PROMPTS.md)

Este documento registra o histórico de interações com assistentes de IA utilizadas como suporte na migração e adaptação do Sistema de Controle de Acessibilidade e Recursos para o banco de dados não-relacional MongoDB (Etapa C3).

## Ferramentas Utilizadas
* Assistente de IA Cooperativo (AI Collaborator)

## Histórico de Interações e Soluções Computacionais

### 1. Configuração da Conexão com o MongoDB (`MongoQueries`)
* **Contexto:** Dúvida sobre como configurar e abrir a conexão com o servidor local do MongoDB utilizando a biblioteca `pymongo` em Python.
* **Solução da IA:** Orientação sobre a sintaxe do `MongoClient` apontando para o host `localhost` na porta padrão `27017` e selecionando a base de dados `acessibilidade` dentro da classe `MongoQueries` (`src/conexion/mongo_queries.py`).
* **Resultado:** Conexão funcional e padronizada para ser reutilizada pelos demais módulos do sistema.

### 2. Conexão Simultânea para Leitura e Migração de Dados
* **Contexto:** Necessidade de conectar ao MySQL e ao MongoDB ao mesmo tempo no script `create_collections_and_data.py` para transferir os registros da C2 para a C3.
* **Solução da IA:** Demonstração de como instanciar o cursor do `mysql.connector` em paralelo com a conexão do `MongoQueries`, além do tratamento de conversão do tipo data (`DATE`) para string antes da inserção no MongoDB.
* **Resultado:** Conexão entre os dois bancos validada e dados transferidos com sucesso para as coleções `locais` e `recursos`.


