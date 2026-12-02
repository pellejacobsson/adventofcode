import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium")


@app.cell
def _():
    from collections import defaultdict

    return (defaultdict,)


@app.function
def read_input(file):
    with open(file, "r") as f:
        return [int(n) for n in f]


@app.cell
def _():
    ids = read_input("input/01_input.txt")
    return (ids,)


@app.cell
def _(defaultdict, ids):
    count = defaultdict(int)
    for id in ids:
        count[id] += 1
    return (count,)


@app.cell
def _(count):
    prod = 1
    for _id in [y[0] for y in sorted(count.items(), key=lambda x: x[1], reverse=True)[:3]]:
        prod *= _id
    return (prod,)


@app.cell
def _(prod):
    prod


@app.cell
def _(count):
    prod2 = 1
    for _id in [y[0] for y in sorted(count.items(), key=lambda x: x[1])[:3]]:
        prod2 *= _id
    return (prod2,)


@app.cell
def _(prod2):
    prod2


if __name__ == "__main__":
    app.run()
