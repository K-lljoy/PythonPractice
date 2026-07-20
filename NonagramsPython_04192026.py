import tkinter as tk
import random

CELL_SIZE = 30
GRID_SIZE = 10

#----------
#Generate Puzzle
#----------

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

#----------
# GUI Game
#----------
class NonogramGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Nonogram")

        self.solution = generate_grid(GRID_SIZE)
        self.row_clues, self.col_clues = generate_clues(self.solution)

        self.player = [[0 for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]

        self.canvas = tk.Canvas(root, width=600, height=600, bg="white")
        self.canvas.pack()

        self.draw_board()

        self.canvas.bind("<Button-1>", self.left_click)
        self.canvas.bind("<Button-3>", self.right_click)

        btn = tk.Button(root, text="Check Solution", command=self.check_solution)
        btn.pack()

    def draw_board(self):
        self.canvas.delete("all")

        offset = 100

        # Draw clues
        for i, clues in enumerate(self.row_clues):
            text = " ".join(map(str, clues))
            self.canvas.create_text(50, offset + i*CELL_SIZE + 15, text=text)

        for i, clues in enumerate(self.col_clues):
            text = "\n".join(map(str, clues))
            self.canvas.create_text(offset + i*CELL_SIZE + 15, 50, text=text)

        # Draw grid
        for r in range(GRID_SIZE):
            for c in range(GRID_SIZE):
                x1 = offset + c * CELL_SIZE
                y1 = offset + r * CELL_SIZE
                x2 = x1 + CELL_SIZE
                y2 = y1 + CELL_SIZE

                self.canvas.create_rectangle(x1, y1, x2, y2, outline="black")

                if self.player[r][c] == 1:
                    self.canvas.create_rectangle(x1, y1, x2, y2, fill="black")
                elif self.player[r][c] == -1:
                    self.canvas.create_text(x1+15, y1+15, text="X", fill="red")

    def get_cell(self, event):
        offset = 100
        col = (event.x - offset) // CELL_SIZE
        row = (event.y - offset) // CELL_SIZE

        if 0 <= row < GRID_SIZE and 0 <= col < GRID_SIZE:
            return row, col
        return None, None

    def left_click(self, event):
        r, c = self.get_cell(event)
        if r is not None:
            self.player[r][c] = 1 if self.player[r][c] != 1 else 0
            self.draw_board()

    def right_click(self, event):
        r, c = self.get_cell(event)
        if r is not None:
            self.player[r][c] = -1 if self.player[r][c] != -1 else 0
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


# ---------------------------
# Run game
# ---------------------------
if __name__ == "__main__":
    root = tk.Tk()
    game = NonogramGame(root)
    root.mainloop()