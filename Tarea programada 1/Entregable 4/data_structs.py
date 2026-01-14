class DataStorage:
    def __init__(self):
        self.dictionary = DictWrapper()
        self.dateCreated = None
        self.timeCreated = None
        self.infoCatCounts = {}
    
    def countInformationCategory(self, category):
        if(category in self.infoCatCounts):
            self.infoCatCounts[category] += 1
        else:
            self.infoCatCounts[category] = 1
        
    
    def setDateTime(self, date, time):
        self.dateCreated = date
        self.timeCreated = time

    def infoToString(self) :
        printable = "{\n"
        for key in self.infoCatCounts:
            printable += "\t" + str(key) + " : " + str(self.infoCatCounts[key]) + "\n"
        printable += "}"
        return printable
    #overriden print function
    def __str__(self):
        printable = "main dictionary: " + str(self.dictionary.mainDict)
        printable += "\ndate-created: " + str(self.dateCreated)
        printable += "\ntime-created: " + str(self.timeCreated)
        printable += "\ninformation-category: " + self.infoToString()

        return(printable)

class DictWrapper:
    def __init__(self):
        self.mainDict = {}

    def createSubDict(self, id):
        self.mainDict[id] = {"alsoCalled" : []}

    def setTitle(self, id, title):
        self.mainDict[id]["title"] = title

    def setURL(self, id, url):
        self.mainDict[id]["url"] = url

    def setFullSummary(self, id, fullSummary):
        self.mainDict[id]["fullSummary"] = fullSummary
    
    def addAlsoCalled(self, id, titles):
        alsocalled = self.mainDict[id]["alsoCalled"]
        alsocalled.extend(titles)

    #overriden print function, solo para que al imprimir la clase se imprima el diccionario 
    def __str__(self):
        return(str(self.mainDict))