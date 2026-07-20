import tkinter as tk
import random

CELL_SIZE = 30
GRID_SIZE = 10
OFFSET = 100

def generate_grid(size, fill_prob=0.5):
    return [[1 if random.random() < fill_prob else 0 for _ in range(size)] for _ in range(size)]

def get_clues(line):
    clues = []
    count = 0
    for cell in line:
        if cell == 1:
            count += 1
        else:
            if count > 0:
                clues.append(count)
                count = 0
    if count > 0:
        clues.append(count)
    return clues if clues else [0]

def generate_clues(grid):
    size = len(grid)
    row_clues = [get_clues(row) for row in grid]
    col_clues = [get_clues([grid[r][c] for r in range(size)]) for c in range(size)]
    return row_clues, col_clues


class NonogramGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Nonogram V2.5")

        self.solution = generate_grid(GRID_SIZE)
        self.row_clues, self.col_clues = generate_clues(self.solution)

        self.player = [[0 for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]

        self.canvas = tk.Canvas(root, width=600, height=600, bg="white")
        self.canvas.pack()

        # Track drag mode
        self.drag_mode = None  # "fill" or "x"

        self.canvas.bind("<Button-1>", self.start_fill)
        self.canvas.bind("<B1-Motion>", self.drag_fill)

        self.canvas.bind("<Button-3>", self.start_x)
        self.canvas.bind("<B3-Motion>", self.drag_x)

        btn = tk.Button(root, text="Check Solution", command=self.check_solution)
        btn.pack()

        self.draw_board()

    def draw_board(self):
        self.canvas.delete("all")

        # Draw clues
        for i, clues in enumerate(self.row_clues):
            text = " ".join(map(str, clues))
            self.canvas.create_text(50, OFFSET + i*CELL_SIZE + 15, text=text)

        for i, clues in enumerate(self.col_clues):
            text = "\n".join(map(str, clues))
            self.canvas.create_text(OFFSET + i*CELL_SIZE + 15, 50, text=text)

        # Draw grid + cells
        for r in range(GRID_SIZE):
            for c in range(GRID_SIZE):
                x1 = OFFSET + c * CELL_SIZE
                y1 = OFFSET + r * CELL_SIZE
                x2 = x1 + CELL_SIZE
                y2 = y1 + CELL_SIZE

                self.canvas.create_rectangle(x1, y1, x2, y2, outline="black")

                if self.player[r][c] == 1:
                    padding = CELL_SIZE * 0.025
                    self.canvas.create_rectangle(
                        x1 + padding,
                        y1 + padding,
                        x2 - padding,
                        y2 - padding,
                        fill="blue"   # ✅ changed to blue
                    )
                elif self.player[r][c] == -1:
                    self.canvas.create_text(x1+15, y1+15, text="X", fill="red")

        # Thick divider lines
        mid = GRID_SIZE // 2
        x = OFFSET + mid * CELL_SIZE
        y = OFFSET + mid * CELL_SIZE

        self.canvas.create_line(x, OFFSET, x, OFFSET + GRID_SIZE * CELL_SIZE, width=3)
        self.canvas.create_line(OFFSET, y, OFFSET + GRID_SIZE * CELL_SIZE, y, width=3)

    def get_cell(self, event):
        col = (event.x - OFFSET) // CELL_SIZE
        row = (event.y - OFFSET) // CELL_SIZE

        if 0 <= row < GRID_SIZE and 0 <= col < GRID_SIZE:
            return row, col
        return None, None

    # -------- LEFT CLICK (FILL) --------
    def start_fill(self, event):
        self.drag_mode = "fill"
        self.apply_action(event)

    def drag_fill(self, event):
        if self.drag_mode == "fill":
            self.apply_action(event)

    # -------- RIGHT CLICK (X) --------
    def start_x(self, event):
        self.drag_mode = "x"
        self.apply_action(event)

    def drag_x(self, event):
        if self.drag_mode == "x":
            self.apply_action(event)

    # -------- APPLY ACTION --------
    def apply_action(self, event):
        r, c = self.get_cell(event)
        if r is not None:
            if self.drag_mode == "fill":
                self.player[r][c] = 1
            elif self.drag_mode == "x":
                self.player[r][c] = -1

            self.draw_board()

    def check_solution(self):
        for r in range(GRID_SIZE):
            for c in range(GRID_SIZE):
                if self.solution[r][c] == 1 and self.player[r][c] != 1:
                    self.show_message("Incorrect! Keep trying.")
                    return
                if self.solution[r][c] == 0 and self.player[r][c] == 1:
                    self.show_message("Incorrect! Keep trying.")
                    return

        self.show_message("You solved it! 🎉")

    def show_message(self, msg):
        top = tk.Toplevel(self.root)
        top.title("Result")
        tk.Label(top, text=msg).pack()
        tk.Button(top, text="OK", command=top.destroy).pack()


if __name__ == "__main__":
    root = tk.Tk()
    game = NonogramGame(root)
    root.mainloop()