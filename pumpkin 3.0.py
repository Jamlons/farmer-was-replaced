import drone
import plants
size = get_world_size()

def plant_pumpkins(area_length):
	iteration = 0
	for y in range(area_length):
		for x in range(area_length):
			if get_water() < 0.75:
				use_item(Items.Water, 1)
			plants.plant_pumpkin()
			if iteration % 2 and x < area_length - 1:
				move(South)
			elif x < area_length - 1:
				move(North)
		move(East)
		iteration += 1

def handle_pumpkin(area_length):

	int_pos_x = get_pos_x()
	int_pos_y = get_pos_y()
	not_ready = []
	while True:
		plant_pumpkins(area_length)
		drone.go_to(int_pos_x, int_pos_y)
		iteration = 0
		
		for _ in range(area_length):
			for _ in range(area_length):			
				if not can_harvest():
					not_ready.append((get_pos_x(), get_pos_y()))
				if get_entity_type() == Entities.Dead_Pumpkin:
					not_ready.append((get_pos_x(), get_pos_y()))
					plants.plant_pumpkin()
					use_item(Items.Fertilizer)	
				if iteration % 2:
					move(South)
				else:
					move(North)
			move(East)
			iteration += 1
			
		while len(not_ready) > 0:
			pos_x, pos_y = not_ready.pop(0)
			drone.go_to(pos_x, pos_y)
			if not can_harvest():
					not_ready.append((get_pos_x(), get_pos_y()))
			if get_entity_type() == Entities.Dead_Pumpkin:
				not_ready.append((get_pos_x(), get_pos_y()))
				plants.plant_pumpkin()
				use_item(Items.Fertilizer)	
				
		drone.go_to(int_pos_x, int_pos_y)
		harvest()

def drone_handler():
	area_length = 6
	area_middle = (area_length / 2) // 1
	large_drones_in_col = 4
	small_drones_in_row = 6
	
	for x in range(1, large_drones_in_col+1):
		for y in range(large_drones_in_col):
			if not spawn_drone(handle_pumpkin, area_length):
				handle_pumpkin(area_length)
				return
			for _ in range(area_length + 1):
				move(North)
		drone.go_to((x * area_length) + (x*1), 0)
	
	drone.go_to(0,size-4)
	
	for y in range(small_drones_in_row):
		if not spawn_drone(handle_pumpkin, 4):
			handle_pumpkin(4)
			return
		for _ in range(4 + 1):
			move(East)
	
	drone.go_to(size-4,0)
	
	for y in range(small_drones_in_row-1):
		if not spawn_drone(handle_pumpkin, 4):
			handle_pumpkin(4)
			return
		for _ in range(4 + 1):
			move(North)
	
	drone.go_to(29,25)
	spawn_drone(handle_pumpkin, 3)
	
	drone.go_to(30,29)
	handle_pumpkin(2)
			
clear()
drone_handler()