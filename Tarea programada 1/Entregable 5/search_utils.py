class Searcher:
    def __init__(self, database):
        self.database = database

    def check_also_called(self, id, palabra):
        #iterate over the also-called for this id
        for entry in self.database[id]["alsoCalled"]:
            if (palabra in entry.lower()): #checks substrings too
                return True
        return False

    def buscar_resultados(self, palabra):
        palabra = palabra.lower()
        matching_ids = []
        for id in self.database:
            #appends if palabra is a substring of any title
            if(palabra in self.database[id]["title"].lower()) : 
                matching_ids.append(id)
            
            #if not found, checks if one of our also_called matches the search
            elif(self.check_also_called(id, palabra)): 
                matching_ids.append(id)
        return matching_ids
