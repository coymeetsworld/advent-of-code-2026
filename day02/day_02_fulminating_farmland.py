import sys

# Create an array that lists the waypoint pattern
WAYPOINT_PATTERN = ['r', 'o', 'y', 'g', 'b', 'v', 'r', 'o', 'y', 'g', 'b', 'v']

"""
    Given the string input, we go character by character and traverse the waypoint pattern. Once we find a match, go to next character until no characters are left.
"""
def calculate_distance_unmodified_path(input_file):

    # Measuring distance robot takes, each waypoint travelled increments by 1
    robot_total_distance = 0

    # The input should just be one string
    robot_program = list(open(input_file, 'r').readline().strip())

    starting_location = 'r' # start at r

    while len(robot_program) > 0:

        waypoint = robot_program.pop(0)

        if starting_location == waypoint:
            robot_total_distance += 6 
            continue
        else:
            distance = 0

        waypoint_pattern = WAYPOINT_PATTERN[WAYPOINT_PATTERN.index(starting_location):]

        while waypoint_pattern[distance] != waypoint:
            distance += 1

        robot_total_distance += distance
        starting_location = waypoint

    return robot_total_distance


"""
    Here we first adjust the input to make the robot travel as far as possible, then calculate distance.
"""
def calculate_distance_modified_path(input_file):

    
    # We will need to iterate and remove waypoints in the input and reconstruct into a new one.
    modified_robot_program = ['r']

    # Convert the input into an array where we can pop out waypoints that we add to new path.
    original_robot_program = list(open(input_file, 'r').readline().strip())
    

    while len(original_robot_program) > 0:

        current_location = modified_robot_program[-1] # Start at red initially, then whatever the last destination added was.

        # Creates a subarray starting with current location onwards. This way in edge cases where we are at 'b' and need to get to 'r', we don't have to loop through the WAYPOINT_PATTERN again.
        # e.g. for starting poiny y our new waypoint pattern is ['y', 'g', 'b', 'v', 'r', 'o', 'y', 'g', 'b', 'v']
        waypoint_pattern = WAYPOINT_PATTERN[WAYPOINT_PATTERN.index(modified_robot_program[-1]):]

        next_waypoint_destination = ''
        max_distance = 0

        for waypoint in original_robot_program:

            # Check edge case if same waypoint is available. If so quit and use that as next waypoint
            if waypoint == current_location:
                next_waypoint_destination = waypoint
                break

            if waypoint_pattern.index(waypoint) - waypoint_pattern.index(current_location) > max_distance:
                next_waypoint_destination = waypoint
                max_distance = waypoint_pattern.index(waypoint) - waypoint_pattern.index(current_location)

        modified_robot_program.append(next_waypoint_destination)
        original_robot_program.pop(original_robot_program.index(next_waypoint_destination))
            
    robot_total_distance = 0

    # pop r starting location
    starting_location = modified_robot_program.pop(0)

    while len(modified_robot_program) > 0:
        end_location = modified_robot_program.pop(0)

        if starting_location == end_location:
            robot_total_distance += 6
            starting_location = end_location
            continue
        else:
            distance = 1

        waypoint_pattern = WAYPOINT_PATTERN[WAYPOINT_PATTERN.index(starting_location[-1]):]

        while waypoint_pattern[distance] != end_location:
            distance += 1

        robot_total_distance += distance
        starting_location = end_location

    return robot_total_distance


def main():
    if len(sys.argv) != 2:
        print("Usage: day_02_fulminating_farmland.py input_file_for_robot_path")
        return -1

    robot_total_distance = calculate_distance_unmodified_path(sys.argv[1])
    print(f"Robot total distance when input is unmodified: {robot_total_distance}")
    robot_total_distance_modified_path = calculate_distance_modified_path(sys.argv[1])
    print(f"Robot total distance when input is modified: {robot_total_distance_modified_path}")

if __name__ == "__main__":
    main()
