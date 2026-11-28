import unittest
from board import Board

class TestBoard(unittest.TestCase):
    def setUp(self):
        self.board = Board(300, 600)

    def test_initialization(self):
        self.assertEqual(len(self.board.grid), 20)
        for row in self.board.grid:
            self.assertEqual(len(row), 10)
            for cell in row:
                self.assertEqual(cell, 0)

    def test_move_piece(self):
        # Mock a current_piece object with position (5, 0) and shape
        self.board.current_piece = {
            'x': 5,
            'y': 0,
            'shape': [(0, 0), (1, 0), (0, 1), (1, 1)]  # Simple 2x2 block for testing
        }
        initial_x = self.board.current_piece['x']
        result = self.board.move_piece(1, 0)
        self.assertTrue(result)
        self.assertEqual(self.board.current_piece['x'], initial_x + 1)

    def test_collision_detection(self):
        # Set a collision by placing a block at (5, 0)
        self.board.grid[0][5] = 1
        # Mock current_piece with position (5, 0) and shape
        self.board.current_piece = {
            'x': 5,
            'y': 0,
            'shape': [(0, 0), (1, 0), (0, 1), (1, 1)]
        }
        result = self.board.check_collision(self.board.current_piece['shape'], self.board.current_piece['x'], self.board.current_piece['y'])
        self.assertTrue(result)

    def test_line_clearing(self):
        for col in range(10):
            self.board.grid[19][col] = 1
        lines_cleared = self.board.clear_lines()
        self.assertEqual(lines_cleared, 1)
        for col in range(10):
            self.assertEqual(self.board.grid[19][col], 0)

    def test_scoring(self):
        self.board.lines_cleared = 1
        self.board.calculate_score(1)
        self.assertGreater(self.board.score, 0)

if __name__ == "__main__":
    unittest.main()
