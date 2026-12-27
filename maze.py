import drone
directions = [North, East, South, West]
index = 0
size = get_world_size()

def spawn_maze():
	plant(Entities.Bush)
	size = get_world_size()
	substance = size * 2**(num_unlocked(Unlocks.Mazes) - 1)
	use_item(Items.Weird_Substance, substance)

def solve_maze_left():
	global index
	while True:
		while get_entity_type() == Entities.Hedge:
			if can_move(directions[index - 1]):
				index = (index - 1) % 4
			if move(directions[index]):
				if get_entity_type() == Entities.Treasure:
					harvest()
					spawn_maze()
			else:
				index = (index + 1) % 4

def solve_maze_right():
	global index
	while True:
		while get_entity_type() == Entities.Hedge:
			if can_move(directions[(index + 1) % 4]):
				index = (index + 1) % 4
			if move(directions[index]):
				if get_entity_type() == Entities.Treasure:
					harvest()
					spawn_maze()
			else:
				index = (index - 1) % 4
	
def drone_handler():
	drone_num = max_drones()
	area_size = size*size / drone_num
	area_length = area_size ** 0.5
	area_middle = (area_length / 2) // 1
	drones_per_col = size / area_length
	
	drone.go_to(area_middle-1, area_middle-1)
	
	for x in range(drones_per_col):
		for y in range(drones_per_col):
			if x % 2:
				solver = solve_maze_left
			else:
				solver = solve_maze_right
			
			if not spawn_drone(solver):
				spawn_maze()
				solver()
				return
			if y < drones_per_col - 1:
				for _ in range(area_length):
					move(North)
		if x < drones_per_col - 1:
			for _ in range(area_length):
				move(East)


clear()			
drone_handler()		
		