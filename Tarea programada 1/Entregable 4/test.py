from data_structs import DataStorage
storage = DataStorage()
dictionary = storage.dictionary
dictionary.createSubDict(id=100)
dictionary.setTitle(100, title="aaaaaaaaaaaaaaas")
dictionary.addAlsoCalled(id=100, otherid=400, otherTitle="byebye")
dictionary.setFullSummary(id=100, fullSummary="helllooooooooooooooo")
url = "https://blabla.com"
dictionary.setURL(100, url)

print(dictionary)