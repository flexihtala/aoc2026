INPUT_FILE_NAME = "input.txt"

def read_input() -> list[int]:
    numbers: list[int] = []

    with open(INPUT_FILE_NAME, "r") as file:
        lines = file.readlines()

    for line in lines:
        numbers.append(int(line))

    return numbers

def get_freq_dict(numbers: list[int]) -> dict[int, int]:
    freq_dict: dict[int, int] = {}

    for number in numbers:
        if number in freq_dict:
            freq_dict[number] += 1
        else:
            freq_dict[number] = 1

    return freq_dict

def print_first_answer() -> None:
    numbers = read_input()
    freq_dict = get_freq_dict(numbers)
    sorted_numbers = [item[0] for item in sorted(freq_dict.items(), key=lambda item: -item[1])]
    result = sorted_numbers[0] * sorted_numbers[1] * sorted_numbers[2]
    print(result)

def print_second_answer() -> None:
    numbers = read_input()
    freq_dict = get_freq_dict(numbers)
    sorted_numbers = [item[0] for item in sorted(freq_dict.items(), key=lambda item: item[1])]
    result = sorted_numbers[0] * sorted_numbers[1] * sorted_numbers[2]
    print(result)

def main() -> None:
    print_first_answer()
    print_second_answer()

if __name__ == "__main__":
    main()

