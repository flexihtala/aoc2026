from dataclasses import dataclass
from functools import partial

class Microwave:
    value: str = "0"
    operations: list[partial]

    def append(self, a: str):
        if self.value == "0":
            self.value = a
            return

        if int(self.value + a) <= 9999:
            self.value += a

    def multiply(self, a: str):
        if int(self.value) * int(a) <= 9999:
            self.value = str(int(self.value) * int(a))

    def divide(self, a: str):
        self.value = str(int(self.value) // int(a))

    def replace(self, a: str, b: str):
        if int(self.value.replace(a, b)):
            self.value = self.value.replace(a, b)

    def octal(self):
        if int(oct(int(self.value))[2:]) <= 9999:
            self.value = oct(int(self.value))[2:]

    def backspace(self):
        if len(self.value) == 1:
            self.value = "0"
            return

        self.value = self.value[:-1]
    
def fill_operations(microwave: Microwave) -> None:
    microwave.operations = [
        partial(microwave.append, "2"),
        partial(microwave.append, "9"),
        partial(microwave.multiply, "5"),
        partial(microwave.multiply, "7"),
        partial(microwave.divide, "3"),
        partial(microwave.replace, "1", "9"),
        partial(microwave.replace, "0", "8"),
        partial(microwave.octal),
        partial(microwave.backspace)
    ]

def print_first_answer():
    microwave = Microwave()
    fill_operations(microwave)

    final_values: set[int] = set()

    for first_op in microwave.operations:
        microwave.value = "0"
        first_op()
        first_value = microwave.value
        for second_op in microwave.operations:
            microwave.value = first_value
            second_op()
            second_value = microwave.value
            for third_op in microwave.operations:
                microwave.value = second_value
                third_op()
                final_values.add(int(microwave.value))
    
    print(sum(final_values))

def print_second_answer():
    microwave = Microwave()
    fill_operations(microwave)

    values: set[str] = {"0"}
    
    for _ in range(16):
        next_values: set[str] = set()
        
        for value in values:
            for operation in microwave.operations:
                microwave.value = value
                operation()
                next_values.add(microwave.value)

        values = next_values
                

    print(sum(set(map(int, values))))

def main():
    print_first_answer()
    print_second_answer()

if __name__ == "__main__":
    main()
