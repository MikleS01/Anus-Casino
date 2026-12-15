import pymongo

client = pymongo.MongoClient('localhost', port=27017)

db = client['AnusCasino']
users_collection = db['Users']