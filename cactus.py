import plants
import ground
import drone
size = get_world_size()

def drone_zoning(f, dir):
	drones = []
	for _ in range(size-1):
		drones.append(spawn_drone(f))
		move(dir)
	f()
	for x in drones:
		wait_for(x)

def plant_cacti():
	current_val = 0
	for x in range(size):
		plants.plant_cactus()
		current_val = measure()
		#sort_cacti_columns(x)
		move(North)
	sort_cacti_columns()
	
def sort_cacti_rows():
	for x in range(1, size):
		cur_x = x
		drone.go_to(cur_x, get_pos_y())
		current_val = measure()
		for i in range(x-1, -1, -1):
			if measure(West) > current_val:
				swap(West)
				move(West)
	move(North)
					
def sort_cacti_columns():
	for y in range(1, size):
		cur_y = y
		drone.go_to(get_pos_x(), cur_y)
		current_val = measure()
		for i in range(y-1, -1, -1):
			if measure(South) > current_val:
				swap(South)
				move(South)
	move(East)

clear()
while True:
	drone_zoning(plant_cacti, East)	
	#drone_zoning(sort_cacti_columns, East)			
	drone_zoning(sort_cacti_rows, North)		
	drone.go_to(0,0)
	harvest()	
	
	