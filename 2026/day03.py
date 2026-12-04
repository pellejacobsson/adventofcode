import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium")


@app.function
def read_input(filename):
    with open(filename, "r") as f:
        grid = set()
        for i, line in enumerate(f):
            for j, s in enumerate(line.strip()):
                if s == "#":
                    grid.add((i, j))
    return grid


@app.cell
def _():
    grid = read_input("input/03_input.txt")
    grid
    return (grid,)


@app.cell
def _(grid):
    i_max = max(grid, key=lambda x: x[0])[0]
    j_max = max(grid, key=lambda x: x[1])[1]
    i_max, j_max
    return (i_max,)


@app.cell
def _(i_max):
    def count_squares1(grid):
        n_squares = 0
        for (i, j) in grid:
            for n in range(1, i_max - i + 1):
                if (i + n, j) in grid and (i, j + n) in grid and (i + n, j + n) in grid:
                    n_squares += 1
        return n_squares

    return (count_squares1,)


@app.cell
def _(i_max):
    def count_squares2(grid):
        n_squares = 0
        for (i, j) in grid:
            for n in range(1, i_max - i + 1):
                for m in range(-n + 1, n + 1):
                    if (i + n, j - m) in grid and (i + m, j + n) in grid and (i + n + m, j + n - m) in grid:
                        n_squares += 1

        return n_squares

    return (count_squares2,)


@app.cell
def _(count_squares1, grid):
    count_squares1(grid)


@app.cell
def _(count_squares2, grid):
    count_squares2(grid)


if __name__ == "__main__":
    app.run()
