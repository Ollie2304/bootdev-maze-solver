class Point:
    def __init__(self, x, y):
        # coords within the window. 0,0 = top-left
        self.x = x
        self.y = y


class Line:
    def __init__(self, point1, point2):
        self.point1 = point1
        self.point2 = point2

    def draw(self, canvas, fill_colour):
        # draw a line between the two points
        canvas.create_line(self.point1.x, self.point1.y, self.point2.x, self.point2.y, fill=fill_colour, width=2)


class Cell:
    def __init__(self, x1, y1, x2, y2, window):
        self.has_right_wall = True
        self.has_left_wall = True
        self.has_top_wall = True
        self.has_bottom_wall = True
        self._win = window
        # left: x1,y1 -> x1,y2 | top-left corner -> bottom-left corner
        self.left_wall = Line(Point(x1, y1), Point(x1, y2))
        # right: x2,y1 -> x2,y2 | top-right corner -> bottom-right corner
        self.right_wall = Line(Point(x2, y1), Point(x2, y2))
        # top: x1,y1 -> x2,y1 | top-left corner -> top-right corner
        self.top_wall = Line(Point(x1, y1), Point(x2, y1))
        # bottom: x1,y2 -> x2,y2 | bottom-left corner -> bottom-right corner
        self.bottom_wall = Line(Point(x1, y2), Point(x2, y2))

        # center point of cell
        self.center = Point((x1 + x2) / 2, (y1 + y2) / 2)

        self.visited = False

    def draw(self):
        if self._win is None:
            return
        colour = "black" if self.has_left_wall else "white"
        self._win.draw_line(self.left_wall, colour)
        colour = "black" if self.has_right_wall else "white"
        self._win.draw_line(self.right_wall, colour)
        colour = "black" if self.has_top_wall else "white"
        self._win.draw_line(self.top_wall, colour)
        colour = "black" if self.has_bottom_wall else "white"
        self._win.draw_line(self.bottom_wall, colour)

    # draws path between two cells
    def draw_move(self, to_cell, undo=False):
        path = Line(self.center, to_cell.center)
        # whenever backtracking through the maze change the colour for better visualization
        colour = "red" if not undo else "gray"
        self._win.draw_line(path, colour)
