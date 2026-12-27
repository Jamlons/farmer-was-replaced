import drone

clear()
change_hat(Hats.Dinosaur_Hat)
num_apples = 1
size = get_world_size()
next_x, next_y = measure()
directions = [North, East, South, West]

def next_move(next_x, next_y):
	cur_x, cur_y = get_pos_x(), get_pos_y()
	
	if next_x < cur_x and move(West):
		return True
	if next_x > cur_x and move(East):
		return True
	if next_y < cur_y and move(South):
		return True
	if next_y > cur_y and move(North):
		return True
	
	for dir in directions:
		if move(dir):
			return True
	
	change_hat(Hats.Brown_Hat)
	change_hat(Hats.Dinosaur_Hat)
	return False
	
def safe_escape():
	for dir in [North, West, East]:
		if move(dir):
			return True
	if get_pos_x() == 0 and move(South):
		return True
		
	change_hat(Hats.Brown_Hat)
	change_hat(Hats.Dinosaur_Hat)
	return False

#Greedy
while num_apples / (size*size) <= 0.03:
	while next_x != get_pos_x() or next_y != get_pos_y():
		if not next_move(next_x, next_y):
			num_apples = 0
			break
	num_apples += 1
	next_x, next_y = measure()

while get_pos_x() != 0 or get_pos_y() != 0:
	if not next_move(0,0):
		break

#Safe
steps_since_bottom = 999
while num_apples < (size*size - 2):
	x,y = get_pos_x(), get_pos_y()
	
	if x == 0 and y == 0:
		steps_since_bottom = 0
	else:
		steps_since_bottom += 1

	tail_all_below = steps_since_bottom > num_apples
	risky_shortcut_limit = num_apples < (size * size) * 0.05
	shortcut_limit = num_apples < (size * size) * 0.35
	
	if risky_shortcut_limit:
		can_jump_up = num_apples < (size * size) - (next_y - y + 4) * size
		can_drop_down = num_apples < (y - 3) * (size - 1)
	elif shortcut_limit:
		can_jump_up = tail_all_below and shortcut_limit and num_apples < (size * size) - (next_y - y + 1) * size
		can_drop_down = shortcut_limit and num_apples < y * (size - 1)
	
	if can_jump_up and x == next_x and x > 0 and y < next_y and next_y < size - 1:
		d = North
	elif can_drop_down and x == 1 and y % 2 == 1 and y > next_y:
		d = West
	elif can_jump_up and next_y == size - 1 and x == size - 1 and y < size - 1:
		d = North
	elif x == 0:
		if y == 0:
			d = East
		else:
			d = South
	elif y == size-1:
		d = West
	elif y % 2 == 0:
		if x < size - 1:
			d = East
		else:
			d = North
	else:
		if x > 1:
			d = West
		else:
			d = North

	if not move(d):
		if not safe_escape():
			num_apples = 1
			tail = []
			next_x, next_y = measure()
			continue

	if get_pos_x() == next_x and get_pos_y() == next_y:
		num_apples += 1
		next_x, next_y = measure()