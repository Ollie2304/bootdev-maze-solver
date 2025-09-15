import random
import time

from draw import Cell


class Maze:
    def __init__(self, x1, y1, num_rows, num_cols, cell_size_x, cell_size_y, win, seed=None):
        self._x1 = x1
        self._y1 = y1
        self._num_rows = num_rows
        self._num_cols = num_cols
        self._cell_size_x = cell_size_x
        self._cell_size_y = cell_size_y
        self._cells = []
        self._win = win
        if seed:
            random.seed(seed)

        self._create_cells()
        self._create_entrance_exit()
        self._break_walls_r(0, 0)
        self._reset_cells_visited()

    # Create a matrix of cells of specified size and draws each one.
    def _create_cells(self):
        for i in range(self._num_cols):
            column = []
            for j in range(self._num_rows):
                # starting x-pos of maze + how far right cell is
                # column pos * width of one cell
                x1 = self._x1 + (i * self._cell_size_x)
                # starting y-pos of maze + how far down cell is
                # row pos * height of one cell
                y1 = self._y1 + (j * self._cell_size_y)
                x2 = x1 + self._cell_size_x
                y2 = y1 + self._cell_size_y
                column.append(Cell(x1, y1, x2, y2, self._win))
            self._cells.append(column)

        for i in range(self._num_cols):
            for j in range(self._num_rows):
                self._draw_cell(i, j)

    # Calculates position in pixels for the cell and draws it
    def _draw_cell(self, column, row):
        if self._win is None:
            return
        # get cell from matrix
        cell = self._cells[column][row]
        # draw the cell
        cell.draw()
        # animate current frame
        self._animate()

    # Updates window to create animated effect
    def _animate(self):
        if self._win is None:
            return
        self._win.redraw()
        time.sleep(0.05)

    # create entrance and exit of maze
    def _create_entrance_exit(self):
        # get top left cell
        entrance_cell = self._cells[0][0]
        # get bottom right cell
        exit_cell = self._cells[-1][-1]
        # remove walls
        entrance_cell.has_top_wall = False
        exit_cell.has_bottom_wall = False

        # redraw the cells with walls removed
        entrance_cell.draw()
        exit_cell.draw()
        self._animate()

    # recursively break walls between cells
    def _break_walls_r(self, col, row):
        # mark the current cell as visited
        self._cells[col][row].visited = True
        while True:
            # list to hold cells its possible to move into
            possible_moves = []
            # check cells around current cell
            # above unless on top row
            if row > 0 and not self._cells[col][row - 1].visited:
                possible_moves.append((col, row - 1, "top"))
            # below unless on bottom row
            if row < self._num_rows - 1 and not self._cells[col][row + 1].visited:
                possible_moves.append((col, row + 1, "bottom"))
            # left unless on first column
            if col > 0 and not self._cells[col - 1][row].visited:
                possible_moves.append((col - 1, row, "left"))
            # right unless on last column
            if col < self._num_cols - 1 and not self._cells[col + 1][row].visited:
                possible_moves.append((col + 1, row, "right"))

            # if there's nowhere to go, draw current cell and break
            if len(possible_moves) == 0:
                self._draw_cell(col, row)
                return

            # else pick random direction
            next_col, next_row, direction = random.choice(possible_moves)

            # remove the walls between current cell and next cell
            if direction == "top":
                self._cells[col][row].has_top_wall = False
                self._cells[next_col][next_row].has_bottom_wall = False
            if direction == "bottom":
                self._cells[col][row].has_bottom_wall = False
                self._cells[next_col][next_row].has_top_wall = False
            if direction == "left":
                self._cells[col][row].has_left_wall = False
                self._cells[next_col][next_row].has_right_wall = False
            if direction == "right":
                self._cells[col][row].has_right_wall = False
                self._cells[next_col][next_row].has_left_wall = False

            # redraw cells
            self._draw_cell(col, row)
            self._draw_cell(next_col, next_row)

            # move to next cell
            self._break_walls_r(next_col, next_row)

    # change all cells visited state back to False
    def _reset_cells_visited(self):
        for column in self._cells:
            for cell in column:
                cell.visited = False

    def _solve_r(self, col, row):
        self._animate()

        # mark current cell as visited
        self._cells[col][row].visited = True

        # check if at end cell
        if col == self._num_cols - 1 and row == self._num_rows - 1:
            return True

        # check if there's no wall and cell hasn't been visited
        # up
        if (row > 0
                and not self._cells[col][row].has_top_wall
                and not self._cells[col][row - 1].visited
        ):
            self._cells[col][row].draw_move(self._cells[col][row - 1])
            if self._solve_r(col, row - 1):
                return True
            self._cells[col][row].draw_move(self._cells[col][row - 1], undo=True)
        # down
        if (row < self._num_rows - 1
                and not self._cells[col][row].has_bottom_wall
                and not self._cells[col][row + 1].visited
        ):
            self._cells[col][row].draw_move(self._cells[col][row + 1])
            if self._solve_r(col, row + 1):
                return True
            self._cells[col][row].draw_move(self._cells[col][row + 1], undo=True)
        # left
        if (col > 0
                and not self._cells[col][row].has_left_wall
                and not self._cells[col - 1][row].visited
        ):
            self._cells[col][row].draw_move(self._cells[col - 1][row])
            if self._solve_r(col - 1, row):
                return True
            else:
                self._cells[col][row].draw_move(self._cells[col - 1][row], undo=True)
        # right
        if (col < self._num_cols - 1
                and not self._cells[col][row].has_right_wall
                and not self._cells[col + 1][row].visited
        ):
            self._cells[col][row].draw_move(self._cells[col + 1][row])
            if self._solve_r(col + 1, row):
                return True
            else:
                self._cells[col][row].draw_move(self._cells[col + 1][row], undo=True)

    # calls _solve_r starting at 0,0
    # returns True if maze was solved else False
    def solve(self):
        return self._solve_r(0, 0)
