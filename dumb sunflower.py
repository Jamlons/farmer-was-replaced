import drone
import plants
size = get_world_size()

def process_sunflower(num_col):
	iteration = 0
	while True:
		for _ in range(num_col):
			for _ in range(size):
				if can_harvest():
					harvest()
				plants.plant_sunflower()
				if get_water() < 0.75:
					use_item(Items.Water, 1)
				if iteration % 2:
					move(North)
				else:
					move(South)
			if iteration % 2:
				move(East)
			else:
				move(West)
		iteration += 1

def drone_zoning():
	drone_num = max_drones()
	area_size = size*size / drone_num
	num_col = area_size / size
	for x in range(drone_num-1):
		spawn_drone(process_sunflower, num_col)
		for _ in range(num_col):
			move(East)
	process_sunflower(num_col)
	
clear()
drone_zoning()