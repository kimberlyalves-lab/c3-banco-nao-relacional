from conexion.mongo_queries import MongoQueries
from utils.helpers import imprimir_tabela

class Relatorios:
    def recursos_por_local(self):
        """Relatório de Sumarização usando $group do MongoDB"""
        mongo = MongoQueries()
        mongo.connect()
        pipeline = [
            {"$group": {"_id": "$situacao", "total": {"$sum": 1}}},
            {"$sort": {"_id": 1}}
        ]
        resultados = list(mongo.db["recursos"].aggregate(pipeline))
        mongo.close()

        colunas = ["Situação do Recurso", "Quantidade Total"]
        linhas = [(r["_id"], r["total"]) for r in resultados]
        
        if linhas:
            imprimir_tabela(colunas, linhas)
        else:
            print("\n  Nenhum documento encontrado para agrupar.")

    def recursos_detalhados(self):
        """Relatório de Junção usando $lookup do MongoDB"""
        mongo = MongoQueries()
        mongo.connect()
        pipeline = [
            {
                "$lookup": {
                    "from": "locais",
                    "localField": "id_local",
                    "foreignField": "id_local",
                    "as": "local_info"
                }
            },
            {"$unwind": "$local_info"},
            {"$sort": {"local_info.nome": 1}}
        ]
        resultados = list(mongo.db["recursos"].aggregate(pipeline))
        mongo.close()

        colunas = ["Nome do Local", "Cidade", "Recurso", "Situação"]
        linhas = [
            (
                r["local_info"].get("nome"),
                r["local_info"].get("cidade"),
                r.get("nome"),
                r.get("situacao")
            )
            for r in resultados
        ]
        
        if linhas:
            imprimir_tabela(colunas, linhas)
        else:
            print("\n  Nenhum dado cruzado encontrado.")
