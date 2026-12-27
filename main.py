import drone
import plants
import ground

size = get_world_size()

def process_companion():
	companion_map = {}
	while True:
		for _ in range(size):
			for _ in range(size):
				pos = (get_pos_x(), get_pos_y())
				
				if pos in companion_map:
					if can_harvest():
						harvest()
					req_plant = companion_map.pop(pos)
					if not plant(req_plant):
						till()
						plant(req_plant)
				
				companion = get_companion()
						
				if companion != None:
					plant_type, target_pos = companion
					companion_map[target_pos] = plant_type
				move(North)
			move(East)

def drone_zoning():
	drone_num = max_drones() - 1
	area_size = size*size / drone_num
	num_col = area_size / size
	for x in range(drone_num-1):
		spawn_drone(process_plants, num_col)
		for _ in range(num_col):
			move(East)
	process_plants(num_col)
	
def process_tile():
	if (get_pos_x() + get_pos_y()) % 2:
		plants.plant_tree()
	elif get_pos_x() % 2:
		plants.plant_carrot()
	else:
		plants.plant_grass()			

def process_plants(num_col):
	while True:
		for _ in range(num_col):
			for _ in range(size):
				if can_harvest():
					harvest()
				process_tile()
			
				if get_water() < 0.75:
					use_item(Items.Water, 1)
				
				if get_entity_type() == Entities.Tree:
					use_item(Items.Fertilizer)	
				move(North)
			move(East)
		for _ in range(num_col):
			move(West)	

clear()
spawn_drone(process_companion)
drone_zoning()