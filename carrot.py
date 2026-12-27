import drone
import plants
import ground

size = get_world_size()

def drone_zoning():
	drone_num = max_drones()
	area_size = size*size / drone_num
	num_col = area_size / size
	for x in range(drone_num-1):
		spawn_drone(process_plants, num_col)
		for _ in range(num_col):
			move(East)
	process_plants(num_col)
	
def process_tile():
	if (get_pos_x() + get_pos_y()) % 2:
		plants.plant_carrot()
	else:
		return 0
	plant_type, (pos_x, pos_y) = get_companion()
	if plant_type == Entities.Grass and not (pos_x + pos_y) % 2:
		return 0
	else:
		return 1

def process_plants(num_col):
	while True:
		for _ in range(num_col):
			for _ in range(size):
				if can_harvest():
					harvest()
				while process_tile():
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
drone_zoning()