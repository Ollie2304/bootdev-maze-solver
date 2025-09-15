from tkinter import Tk, BOTH, Canvas


class Window:
    def __init__(self, width, height):
        # Create the main window with title
        self.__root = Tk()
        self.__root.title("Maze Solver")

        # Create canvas widget within window with given dimensions
        self.__canvas = Canvas(self.__root, bg="white", width=width, height=height)
        # Make the canvas widget fill the entire window
        self.__canvas.pack(fill=BOTH, expand=1)

        # Track if window loop is active
        self.__running = False
        # Handle user pressing "X" button
        self.__root.protocol("WM_DELETE_WINDOW", self.close)

    def redraw(self):
        # Redraw all graphics in window
        self.__root.update()
        self.__root.update_idletasks()

    def wait_for_close(self):
        # While running constantly redraw window graphics until closed
        self.__running = True
        while self.__running:
            self.redraw()

    def close(self):
        # Stop the window loop when window is closed
        self.__running = False

    def draw_line(self, line, fill_colour):
        # Draw a line on the canvas between two points in specified colour
        line.draw(self.__canvas, fill_colour)
