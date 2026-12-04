import pymongo

class MongoQueries:
    def __init__(self):
        self.host = "localhost"
        self.port = 27017
        self.database_name = "acessibilidade"
        self.client = None
        self.db = None

    def connect(self):
        self.client = pymongo.MongoClient(f"mongodb://{self.host}:{self.port}/")
        self.db = self.client[self.database_name]

    def close(self):
        if self.client:
            self.client.close()
