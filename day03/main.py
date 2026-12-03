INPUT_FILE_NAME = "input.txt"

def read_input() -> list[str]:
    with open(INPUT_FILE_NAME, "r") as file:
        lines = file.readlines()

    return lines

def count_squares(field: list[str], y: int, x: int, saved_squares: set[frozenset[tuple[int, int]]]) -> int:
    count = 0

    for i in range(y, len(field)):
        row = field[i]
        for j in range(x+1, len(row)):
            cell = row[j]
            if 0 <= y + j - x < len(field) and 0 <= i + j - x < len(field) and 0 <= x - i + y < len(row) and 0 <= j - i + y < len(row):
                if field[y][x] == cell == field[y+j-x][x-i+y] == field[i+j-x][j-i+y] == "#":
                    square = frozenset([(y, x), (i, j), (y+j-x, x-i+y), (i+j-x, j-i+y)])
                    if square not in saved_squares:
                        count += 1
                        saved_squares.add(square)
    return count

def print_second_answer() -> None:
    field = read_input()
    count = 0
    saved_squares = set()

    for i in range(len(field)):
        row = field[i]
        for j in range(len(row)):
            cell = row[j]
            if cell == ".":
                continue

            count += count_squares(field, i, j, saved_squares)

    print(count)

def print_first_answer() -> None:
    field = read_input()
    count = 0

    for i in range(len(field)):
        row = field[i]
        for j in range(len(row)):
            cell = row[j]
            if cell == ".":
                continue

            for k in range(j+1, len(row)):
                if i + k - j < len(field):
                    if field[i][j] == field[i][k] == field[i+k-j][j] == field[i+k-j][k] == "#":
                        count += 1

    print(count)

def main() -> None:
    print_first_answer()
    print_second_answer()

if __name__ == "__main__":
    main()
