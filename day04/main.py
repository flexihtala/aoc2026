TEST_BARCODES = ["rgbrgbrgbr"]
INPUT_FILE_NAME = "input.txt"

def read_input(concat: bool) -> list[str]:
    with open(INPUT_FILE_NAME, "r") as file:
        lines = file.readlines()
    
    lines = [line.strip() for line in lines]

    return ["".join(lines)] if concat else lines

def get_answer_for_barcode(barcode: str) -> int:
    solved = False
    
    answer = 1
    while not solved:
        flag = False
        for i in range(answer):
            unique_symbols = set()
            for j in range(i, len(barcode), answer):
                if barcode[j] != "?":
                    unique_symbols.add(barcode[j])
 
            if len(unique_symbols) > 1:
                flag = True
            
        if not flag:
            solved = True

        if not solved:
            answer += 1

    return answer

def print_first_answer(use_concat_on_reading: bool = False) -> None:
    barcodes = read_input(use_concat_on_reading)

    results = []

    for barcode in barcodes:
        results.append(get_answer_for_barcode(barcode))

    print(results)
    print(sum(results))

def print_second_answer() -> None:
    print_first_answer(True)

def main() -> None:
    print_first_answer()
    print_second_answer()

if __name__ == "__main__":
    main()

