import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import numpy as np

    return (np,)


@app.function
def read_input(filename):
    eqs = []
    with open(filename, "r") as f:
        for line in f:
            eqs.append(line.strip().split())
    return eqs


@app.cell
def _(np):
    def get_vars(eqs):
        vars = set()
        for v in eqs:
            vars.add("x_" + v[0])
            vars.add("y_" + v[0])
            if v[2] == "between":
                vars.add("x_" + v[3])
                vars.add("y_" + v[3])
                vars.add("x_" + v[5])
                vars.add("y_" + v[5])
            elif v[2] != "at":
                vars.add("x_" + v[4])
                vars.add("y_" + v[4])
        var2j = {v: i for i, v in enumerate(sorted(vars))}
        j2var = {v: k for k, v in var2j.items()}
        return var2j, j2var

    def make_sys(eqs):
        var2j, j2var = get_vars(eqs)
        n_vars = len(var2j)
        n_eqs = len(eqs)
        A = np.zeros((2 * n_eqs, n_vars))
        b = np.zeros((2 * n_eqs, 1))
        for i, v in enumerate(eqs):
            x1, y1 = "x_" + v[0], "y_" + v[0]
            if v[2] == "between":
                x2, y2 = "x_" + v[3], "y_" + v[3]
                x3, y3 = "x_" + v[5], "y_" + v[5]
                A[i, var2j[x1]] = 1
                A[i + n_eqs, var2j[y1]] = 1
                A[i, var2j[x2]] = -0.5
                A[i + n_eqs, var2j[y2]] = -0.5
                A[i, var2j[x3]] = -0.5
                A[i + n_eqs, var2j[y3]] = -0.5
            elif v[2] == "at":
                A[i, var2j[x1]] = 1
                A[i + n_eqs, var2j[y1]] = 1
                b_x, b_y = [int(s) for s in v[3].split(",")]
                b[i] = b_x
                b[i + n_eqs] = b_y
            else:
                x2, y2 = "x_" + v[4], "y_" + v[4]
                b_x, b_y = [int(s) for s in v[2].split(",")]
                A[i, var2j[x1]] = 1
                A[i + n_eqs, var2j[y1]] = 1
                A[i, var2j[x2]] = -1
                A[i + n_eqs, var2j[y2]] = -1
                b[i] = b_x
                b[i + n_eqs] = b_y

        return A, b

    return get_vars, make_sys


@app.cell
def _(get_vars):
    eqs = read_input("input/07_input.txt")
    var2j, j2var = get_vars(eqs)
    return eqs, var2j


@app.cell
def _(eqs, make_sys):
    A, b = make_sys(eqs)
    return A, b


@app.cell
def _(A, b, np):
    n = A.shape[1]
    rA = np.linalg.matrix_rank(A)
    rAb = np.linalg.matrix_rank(np.hstack([A, b]))
    return n, rA, rAb


@app.cell
def _(n, rA, rAb):
    n, rA, rAb


@app.cell
def _(A, np, var2j):
    _, s, Vt = np.linalg.svd(A)
    rank = int((s > 1e-10 * s[0]).sum())
    N = Vt[rank:]
    for name in ["x_X", "y_X", "x_SHOVEL", "y_SHOVEL"]:
        c = np.abs(N[:, var2j[name]]).max()
        print(f"{name:10s} max|komp| = {c:.1e}  bestämd: {c < 1e-9}")


@app.cell
def _(A, b, np):
    x, _, _, _ = np.linalg.lstsq(A, b, rcond=None)
    return (x,)


@app.cell
def _(var2j, x):
    x_SHOVEL, y_SHOVEL = round(x[var2j["x_SHOVEL"],0]), round(x[var2j["y_SHOVEL"], 0])
    print(f"{x_SHOVEL},{y_SHOVEL}")


@app.cell
def _(var2j, x):
    x_X, y_X = round(x[var2j["x_X"],0]), round(x[var2j["y_X"], 0])
    print(f"{x_X},{y_X}")


if __name__ == "__main__":
    app.run()
