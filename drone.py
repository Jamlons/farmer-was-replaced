def go_to(target_x, target_y):
	length = get_world_size()
	
	while get_pos_x() != target_x:
		if (target_x - get_pos_x()) % length < length / 2:
			move(East)
		else:
			move(West)
			
	while get_pos_y() != target_y:
		if (target_y - get_pos_y()) % length < length / 2:
			move(North)
		else:
			move(South)
			
def for_all(f):
	def row():
		for _ in range(get_world_size()-1):
			f()
			move(East)
		f()
	for _ in range(get_world_size()):
		if not spawn_drone(row):
			row()
		move(North)

def water_everything(percentage):
	while True:
		for _ in range(get_world_size()):
			for _ in range(get_world_size()):
				if get_water() < percentage:
					use_item(Items.Water, 1)
				move(North)
			move(East)