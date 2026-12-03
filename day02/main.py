TEST_PROGRAM = "roygbvroygbvroygbv"
INPUT_FILE_NAME = "input.txt"
BASE_WAYPOINTS = "roygbv"

def read_input() -> str:
    with open(INPUT_FILE_NAME, "r") as file:
        line = file.readline()

    return line.strip()

def get_count_for_point(point: str, pointer: int) -> tuple[int, int]:
    current_point = ""
    prev_pointer = pointer

    while current_point != point:
        pointer += 1
        current_point = BASE_WAYPOINTS[pointer % 6]

    return (pointer - prev_pointer, pointer)

def print_first_answer(program: str | None = None) -> None:
    steps = 0
    current_pointer = 0

    if not program:
        program = read_input()
 
    for point in program:
        count, pointer = get_count_for_point(point, current_pointer)
        steps += count
        current_pointer = pointer

    print(steps)

def print_second_answer() -> None:
    program = read_input()
    point_costs: dict[str, int] = {
        "r": 1, "o": 6, "y": 5, "g": 4, "b": 3, "v": 2
    }

    program_with_costs = [(point, point_costs[point]) for point in program]
    long_program = "".join([point[0] for point in sorted(program_with_costs, key=lambda item: item[1])])
    print_first_answer(long_program)

def main() -> None:
    print_first_answer()
    print_second_answer()

if __name__ == "__main__":
    main()
