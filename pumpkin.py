import ground
import drone
import plants
size = get_world_size()

def pumpkin_harvester():
	change_hat(Hats.Traffic_Cone)
	dead_pumpkins = []
	not_grown = []
	while True:
		for _ in range(10):
			do_a_flip()
		drone.go_to(0,0)
		measurement = measure()
		drone.go_to(size-1, size-1)
		measurement2 = measure()
		if measurement == measurement2:
			harvest()
			continue
		for _ in range(size):
			for _ in range(size):
				if get_entity_type() == Entities.Dead_Pumpkin:
					dead_pumpkins.append((get_pos_x(), get_pos_y()))
				move(North)
			move(East)
		# While there are dead pumpkins
		while len(dead_pumpkins) > 0:
			pos_x, pos_y = dead_pumpkins.pop(0)
			drone.go_to(pos_x, pos_y)
			
			if not can_harvest():
				dead_pumpkins.append((get_pos_x(), get_pos_y())) 
			if get_entity_type() == Entities.Dead_Pumpkin:
				plants.plant_pumpkin()
				dead_pumpkins.append((get_pos_x(), get_pos_y()))	
		# No more dead pumpkins - harvest time
		drone.go_to(size-1, size-1)
		while not can_harvest():
			do_a_flip()
		harvest()
				
def pumpkin_planter():
	drone_num = max_drones() - 1
	area_size = size*size / drone_num
	num_col = area_size / size
	for x in range(drone_num-1):
		spawn_drone(process_pumpkins, num_col)
		for _ in range(num_col):
			move(East)
	process_pumpkins(num_col)

def process_pumpkins(num_col):
	while True:
		for _ in range(num_col):
			for _ in range(size):
				plants.plant_pumpkin()
				move(North)
			move(East)
			
		for _ in range(num_col):
			move(West)
		
		
clear()
spawn_drone(pumpkin_harvester)
pumpkin_planter()