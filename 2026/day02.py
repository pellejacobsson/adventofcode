import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium")


@app.cell
def _():
    from collections import defaultdict


@app.cell
def _():
    with open("input/02_input.txt", "r") as _f:
        instructions = _f.readline().strip()
    instructions
    return (instructions,)


@app.cell
def _():
    part = "roygbv"
    dist = {}
    for i, s1 in enumerate(part):
        for j, s2 in enumerate(part):
            d = j - i
            dist[s1, s2] = d if d > 0 else d + 6
    return (dist,)


@app.cell
def _(dist, instructions):
    tot_dist = 0
    current = "r"
    for instruction in instructions:
        tot_dist += dist[current, instruction]
        current = instruction
    tot_dist


@app.cell
def _(instructions):
    set(instructions)


@app.cell
def _(instructions):
    (len(instructions) - 4) * 6 + 3 * 5 + 4


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
