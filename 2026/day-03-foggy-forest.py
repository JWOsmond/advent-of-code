import numpy as np


class SquareHunter:
    def __init__(self, forest: np.ndarray):
        self.forest = forest
        self.nrow, self.ncol = forest.shape

    def num_squares(self, top_l_i, top_l_j) -> int:
        if self.forest[top_l_i, top_l_j] != "#":
            return 0
        size = 1
        square_count: int = 0
        while top_l_i + size < self.nrow and top_l_j + size < self.ncol:
            if (
                forest[top_l_i, top_l_j + size] == "#"
                and forest[top_l_i + size, top_l_j] == "#"
                and forest[top_l_i + size, top_l_j + size] == "#"
            ):
                square_count += 1
            size += 1
        return square_count

    def hunt_squares(self) -> int:
        square_count: int = 0
        for i in range(self.nrow):
            for j in range(self.ncol):
                square_count += self.num_squares(i, j)
        return square_count


if __name__ == "__main__":
    with open("2026/input/forest.txt") as f:
        forest_lines = f.readlines()
    forest = np.array([list(line.strip()) for line in forest_lines])
    sh = SquareHunter(forest)
    print(sh.hunt_squares())
