from conexion.mongo_queries import MongoQueries

class SplashScreen:
    def mostrar(self):
        print("#" * 65)
        print("#              SISTEMA DE ACESSIBILIDADE E RECURSOS             #")
        print("#                                                               #")
        print("#   CRIADO POR: KIMBERLY ALVES DOS SANTOS                       #")
        print("#                                                               #")
        print("#   DISCIPLINA: BANCO DE DADOS (C3 - MONGODB)                   #")
        print("#               2026/2                                          #")
        print("#   PROFESSOR:  HOWARD ROATTI                                   #")
        print("#" * 65)
        print("Inicializando conexão com o MongoDB...")
        
        try:
            mongo = MongoQueries()
            mongo.connect()
            total_locais = mongo.db["locais"].count_documents({})
            total_recursos = mongo.db["recursos"].count_documents({})
            mongo.close()
            
            print(f"\n📊 [STATUS DO SISTEMA]")
            print(f"   -> {total_locais} locais mapeados no banco.")
            print(f"   -> {total_recursos} recursos de acessibilidade cadastrados.")
        except Exception as e:
            print(f"\nModo offline: {e}")
        
        print("=" * 65)
