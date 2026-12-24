
# Autonomous Robot Simulator
# Project 001 - Milestone 1

maze = [
    list("#########"), # This is a wall in the form of a list. Yes they had to do this 
    list("#...#...#"), # back in the day. It was a pain in the ass and it still is 
    list("#.#.#.#.#"),
    list("#.#...#.#"),
    list("#.###.#.#"),
    list("#.....G.#"),
    list("#########")
]

robot_position = [1, 1]
goal_position = [6, 5]
# This counts only moves that successfully change the robot's position.
move_count = 0


def display_maze():
    for y, row in enumerate(maze):
        for x, cell in enumerate(row):
            if [x, y] == robot_position:
                print("R", end=" ")
            else:
                print(cell, end=" ")
        print()


def move_robot(direction):
    # "global" lets this function change move_count instead of creating a local copy.
    global move_count

    x, y = robot_position

    movements = {
        "w": (0, -1),
        "s": (0, 1),
        "a": (-1, 0),
        "d": (1, 0)
    }

    if direction not in movements:
        print("Invalid direction!")
        return

    dx, dy = movements[direction]

    new_x = x + dx
    new_y = y + dy

    # Check boundaries before trying to read from the maze.
    if new_y < 0 or new_y >= len(maze):
        print("Outside the map!")
        return

    if new_x < 0 or new_x >= len(maze[new_y]):
        print("Outside the map!")
        return

    if maze[new_y][new_x] == "#":
        print("Obstacle detected!")
    else:
        # This branch runs only when the destination is open, so it is safe to move.
        robot_position[0] = new_x
        robot_position[1] = new_y
        # += 1 is shorthand for move_count = move_count + 1.
        move_count += 1


while True:
    display_maze()

    if robot_position == goal_position:
        # An f-string replaces {move_count} with the current counter value.
        print(f"Destination reached in {move_count} moves!")
        break

    command = input("Move (W/A/S/D), R to reset, or Q to quit: ").lower()

    if command == "r":
        robot_position[0] = 1
        robot_position[1] = 1
        move_count = 0
        print("Simulation reset.")
        continue

    if command == "q":
        print("Simulation ended.")
        break

    move_robot(command)
