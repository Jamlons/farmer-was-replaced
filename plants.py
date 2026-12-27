def plant_cactus():
	if get_ground_type() != Grounds.Soil:
		till()
	plant(Entities.Cactus)

def plant_pumpkin():
	if get_ground_type() != Grounds.Soil:
		till()
	plant(Entities.Pumpkin)
	
def plant_sunflower():
	if get_ground_type() != Grounds.Soil:
		till()
	plant(Entities.Sunflower)

def plant_carrot():
	if get_ground_type() != Grounds.Soil:
		till()
	plant(Entities.Carrot)

def plant_bush():
	if get_ground_type() == Grounds.Soil:
		till()
	plant(Entities.Bush)

def plant_tree():
	if get_ground_type() == Grounds.Soil:
		till()
	plant(Entities.Tree)

def plant_grass():
	if get_ground_type() == Grounds.Soil:
		till()
	plant(Entities.Grass)