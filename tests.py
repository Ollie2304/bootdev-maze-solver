import unittest

from maze import Maze


class Tests(unittest.TestCase):
    def test_maze_create_cells(self):
        num_cols = 12
        num_rows = 10
        maze = Maze(0, 0, num_rows, num_cols, 10, 10, None)
        self.assertEqual(len(maze._cells[0]), num_rows)
        self.assertEqual(len(maze._cells), num_cols)

    def test_maze_entrance_exit(self):
        num_cols = 20
        num_rows = 10
        maze = Maze(0, 0, num_rows, num_cols, 10, 10, None)
        self.assertFalse(maze._cells[0][0].has_top_wall)
        self.assertFalse(maze._cells[num_cols - 1][num_rows - 1].has_bottom_wall)

    def test_maze_reset_visited(self):
        num_cols = 16
        num_rows = 10
        maze = Maze(0, 0, num_rows, num_cols, 10, 10, None)
        for col in maze._cells:
            for cell in col:
                self.assertEqual(cell.visited, False)


if __name__ == '__main__':
    unittest.main()
