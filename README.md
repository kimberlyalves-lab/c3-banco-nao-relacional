# Sistema de Controle de Acessibilidade e Recursos (MongoDB)

Projeto acadêmico (Disciplina: Banco de Dados, Etapa C3, Semestre 2026/2, Prof. Howard Roatti) que integra Python (PyMongo) a um banco de dados não-relacional MongoDB (visualizado no MongoDB Compass) seguindo o padrão MVC.

## Integrante
* Kimberly Alves dos Santos - 25110020

## Estrutura do Banco de Dados (`acessibilidade`)
* `locais`: Dados dos estabelecimentos (`id_local`, `nome`, `tipo`, `endereco`, `cidade`).
* `recursos`: Itens de acessibilidade vinculados (`id_recurso`, `id_local`, `nome`, `tipo_deficiencia`, `situacao`, `data_verificacao`). Validações de integridade e restrições de status (`FUNCIONANDO`, `EM MANUTENCAO`, `INEXISTENTE`) são gerenciadas pela aplicação.

## Estrutura do Repositório
* `diagrams/`: Modelagem relacional original (`.mwb` e `.png`).
* `src/`: Código-fonte (`conexion/`, `controller/`, `model/`, `reports/`, `utils/`, além de `create_collections_and_data.py` e `principal.py`).

## Como Executar

1. **Instalação de Dependências:**
   Com o Python 3 e o MongoDB em execução (porta `27017`), instale os drivers:
   ```bash
   pip install pymongo mysql-connector-python
   ```

2. **Migração de Dados (MySQL para MongoDB):**
   *Observação:* Para executar a migração do zero, certifique-se de que o banco de dados relacional `acessibilidade` (da Etapa C2) esteja ativo e populado no serviço MySQL local. Configure as credenciais de acesso no arquivo `src/create_collections_and_data.py` e execute:
   * **Windows (PowerShell):** `$env:PYTHONPATH="src"; py src/create_collections_and_data.py`
   * **Linux / macOS:** `PYTHONPATH=src python3 src/create_collections_and_data.py`

3. **Execução do Sistema:**
   * **Windows (PowerShell):** `$env:PYTHONPATH="src"; py src/principal.py`
   * **Linux / macOS:** `PYTHONPATH=src python3 src/principal.py`

## Relatórios Estatísticos (Aggregation Pipeline)
1. **Contagem de Recursos por Situação:** Agrupamento via `$group`.
2. **Relatório Detalhado de Acessibilidade:** Junção das coleções via `$lookup` e `$unwind`.

## Link do Vídeo
https://youtu.be/z12vNXxsH0E
