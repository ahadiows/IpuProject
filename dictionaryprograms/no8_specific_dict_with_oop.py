dic = {}

class person:
	def __init__(self, name, age, job, stand):
		self.name = name
		self.age = age
		self.job = job
		self.stand = stand

standuser = person("Satoru Akefu","89","Head Doctor Of TG University Hospital", "Wonder Of U")

standuserdict = standuser.__dict__


print(standuserdict)
