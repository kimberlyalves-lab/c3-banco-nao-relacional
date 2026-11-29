import mysql.connector
from conexion.mongo_queries import MongoQueries

def migrar_dados():
    mysql_conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Rebeca2010@",
        database="acessibilidade"
    )
    cursor = mysql_conn.cursor(dictionary=True)

    mongo = MongoQueries()
    mongo.connect()

    mongo.db["locais"].drop()
    mongo.db["recursos"].drop()

    cursor.execute("SELECT * FROM locais")
    locais = cursor.fetchall()
    if locais:
        mongo.db["locais"].insert_many(locais)
    print(f"Coleção 'locais' criada com {len(locais)} documentos migrados.")

    cursor.execute("SELECT * FROM recursos")
    recursos = cursor.fetchall()
    for r in recursos:
        if r.get("data_verificacao"):
            r["data_verificacao"] = str(r["data_verificacao"])
    if recursos:
        mongo.db["recursos"].insert_many(recursos)
    print(f"Coleção 'recursos' criada com {len(recursos)} documentos migrados.")

    cursor.close()
    mysql_conn.close()
    mongo.close()
    print("Migração concluída com sucesso!")

if __name__ == "__main__":
    migrar_dados()
