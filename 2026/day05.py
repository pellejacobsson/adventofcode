import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium")


@app.cell
def _():
    from itertools import product
    from collections import deque

    return deque, product


@app.cell
def _(deque, product):
    def read_input(filename):
        with open(filename, "r") as f:
            return [s[1:-1] for s in f.readline().strip().split(" ")]
        
    def apply_button(display, button):
        if button.startswith("/"):
            display = str(int(int(display) / int(button[1:])))
        elif ">" in button:
            display = display.replace(button[0], button[3])
        elif button.startswith("*"):
            display = str(int(display) * int(button[1:]))
        elif button == "bksp":
            display = display[:-1]
            if len(display) == 0:
                display = "0"
        elif button == "oct":
            display = f"{int(display):o}"
        else:
            if display == "0":
                display = button
            else:
                display += button

        return display

    def part1(buttons):
        vals = []
        for sequence in product(buttons, repeat=3):
            display = "0"
            for button in sequence:
                display = apply_button(display, button)
            vals.append(display)

        return sum(int(s) for s in set(vals))

    def part2(start, buttons):
        seen = {start}
        queue = deque([start])
        while queue:
            display = queue.popleft()
            for button in buttons:
                display_new = apply_button(display, button)
                if len(display_new) > 4:
                    continue
                if display_new not in seen:
                    seen.add(display_new)
                    queue.append(display_new)
        return sum(int(s) for s in seen)

    return part1, part2, read_input


@app.cell
def _(read_input):
    buttons = read_input("input/05_input.txt")
    buttons
    return (buttons,)


@app.cell
def _(buttons, part1):
    part1(buttons)


@app.cell
def _(buttons, part2):
    part2("0", buttons)


if __name__ == "__main__":
    app.run()
