import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium")


@app.cell
def _():
    from itertools import product, cycle, islice
    import re

    return cycle, islice, product


@app.function
def read_input(filename):
    with open(filename, "r") as f:
        return [s.strip() for s in f]


@app.cell
def _():
    bcodes = read_input("input/04_input.txt")
    return (bcodes,)


@app.cell
def _(cycle, islice, product):
    def find_shortest(bcode):
        l = len(bcode)
        parts = {x for x in bcode if x != "?"}
        for n in range(1, l + 1):
            for p in product("roygbv", repeat=n):
                if not parts.issubset(p):
                    continue
                r = l // n + 1
                cand = list(islice(cycle(p), l))
                if all(p == "?" or p == c for p, c in zip(bcode, cand)):
                    return "".join(p)
        return None

    def find_shortest2(bcode):
        l = len(bcode)
        for n in range(1, l + 1):
            cand = [None] * n
            for i, c in enumerate(bcode):
                if c == "?":
                    continue
                j = i % n
                if cand[j] is None:
                    cand[j] = c
                else:
                    if cand[j] != c:
                        break
            else:
                return cand

    return (find_shortest2,)


@app.cell
def _(find_shortest2):
    def part1(bcodes):
        tot = 0
        for bcode in bcodes:
            res = find_shortest2(bcode)
            if res is not None:
                tot += len(res)
            else:
                print(f"No shortest found for {bcode}")

        return tot

    def part2(bcodes):
        bcode = "".join(bcodes)
        res = find_shortest2(bcode)
        return len(res)

    return part1, part2


@app.cell
def _(bcodes, part1):
    part1(bcodes)


@app.cell
def _(bcodes, part2):
    part2(bcodes)


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
