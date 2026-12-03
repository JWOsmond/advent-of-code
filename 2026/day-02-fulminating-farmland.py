class Robot:
    order: str = "roygbv"
    letter_number: dict[str, int] = dict(zip(order, range(6)))

    def __init__(self):
        self.pos = "r"
        self.dist = 0

    def go_to_next(self, letter: str) -> None:
        if self.pos == letter:
            self.dist += 6
        elif self.letter_number[self.pos] < self.letter_number[letter]:
            self.dist += self.letter_number[letter] - self.letter_number[self.pos]
        else:
            self.dist += 6 + self.letter_number[letter] - self.letter_number[self.pos]
        self.pos = letter


def get_letters(instructions: str, letter: str) -> str:
    string: str = ""
    for l in instructions:
        if l == letter:
            string += l
    return string


def maximal_distance_route(instructions: str) -> str:
    return (
        get_letters(instructions, "r")
        + get_letters(instructions, "v")
        + get_letters(instructions, "b")
        + get_letters(instructions, "g")
        + get_letters(instructions, "y")
        + get_letters(instructions, "o")
    )


if __name__ == "__main__":
    with open("2026/input/robot_instructions.txt") as f:
        instructions = f.readlines()[0]
    robot1 = Robot()
    robot2 = Robot()
    for letter in instructions:
        robot1.go_to_next(letter)
    print(robot1.dist)
    for letter in maximal_distance_route(instructions):
        robot2.go_to_next(letter)
    print(robot2.dist)
