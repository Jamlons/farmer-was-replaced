def fully_till_ground():
	length = get_world_size()
	
	for x in range(length):
		child = spawn_drone(child_drone_till)
		move(East)
		wait_for(child)

def child_drone_till():
	length = get_world_size()
	
	for x in range(length):
		till()
		move(North)