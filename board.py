import random
from typing import List, Tuple, Dict

class Board:
    def __init__(self, canvas_width: int = 300, canvas_height: int = 600):
        self.cols = 10
        self.rows = 20
        self.grid = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        self.score = 0
        self.lines_cleared = 0
        self.level = 1
        self.is_paused = False
        self.game_over = False
        self.PIECE_COLORS = {
            'I': '#00FFFF', 'O': '#FFD700', 'T': '#A020F0',
            'S': '#00FF00', 'Z': '#FF4500', 'J': '#1E90FF', 'L': '#FFA500'
        }
        self.SHAPES = {
            'I': [[(0, 1), (1, 1), (2, 1), (3, 1)], [(2, 0), (2, 1), (2, 2), (2, 3)], [(0, 2), (1, 2), (2, 2), (3, 2)], [(1, 0), (1, 1), (1, 2), (1, 3)]],
            'O': [[(1, 0), (2, 0), (1, 1), (2, 1)]],
            'T': [[(1, 0), (0, 1), (1, 1), (2, 1)], [(1, 0), (1, 1), (2, 1), (1, 2)], [(0, 1), (1, 1), (2, 1), (1, 2)], [(1, 0), (0, 1), (1, 1), (1, 2)]],
            'S': [[(1, 0), (2, 0), (0, 1), (1, 1)], [(1, 0), (1, 1), (2, 1), (2, 2)], [(1, 1), (2, 1), (0, 2), (1, 2)], [(0, 0), (0, 1), (1, 1), (1, 2)]],
            'Z': [[(0, 0), (1, 0), (1, 1), (2, 1)], [(2, 0), (1, 1), (2, 1), (1, 2)], [(0, 1), (1, 1), (1, 2), (2, 2)], [(1, 0), (0, 1), (1, 1), (0, 2)]],
            'J': [[(0, 0), (0, 1), (1, 1), (2, 1)], [(1, 0), (2, 0), (1, 1), (1, 2)], [(0, 1), (1, 1), (2, 1), (2, 2)], [(1, 0), (1, 1), (0, 2), (1, 2)]],
            'L': [[(2, 0), (0, 1), (1, 1), (2, 1)], [(1, 0), (1, 1), (1, 2), (2, 2)], [(0, 1), (1, 1), (2, 1), (0, 2)], [(0, 0), (1, 0), (1, 1), (1, 2)]]
        }
        self.next_piece = self.get_next_piece()
        self.current_piece = None
        self.spawn_new_piece()

    def get_next_piece(self) -> Dict:
        t = random.choice(list(self.SHAPES.keys()))
        return {'type': t, 'rotation': 0, 'shape': self.SHAPES[t][0], 'x': 3, 'y': 0}

    def spawn_new_piece(self) -> None:
        self.current_piece = self.next_piece or self.get_next_piece()
        self.next_piece = self.get_next_piece()
        if self.check_collision(self.current_piece['shape'], self.current_piece['x'], self.current_piece['y']):
            self.game_over = True

    def check_collision(self, shape: List[Tuple[int, int]], x: int, y: int) -> bool:
        for dx, dy in shape:
            ax, ay = x + dx, y + dy
            if not (0 <= ax < self.cols and 0 <= ay < self.rows) or self.grid[ay][ax] != 0:
                return True
        return False

    def move_piece(self, dx: int, dy: int) -> bool:
        if not self.current_piece or self.is_paused or self.game_over:
            return False
        nx, ny = self.current_piece['x'] + dx, self.current_piece['y'] + dy
        if not self.check_collision(self.current_piece['shape'], nx, ny):
            self.current_piece['x'] = nx
            self.current_piece['y'] = ny
            return True
        return False

    def rotate_piece(self, direction: str = 'clockwise') -> bool:
        if not self.current_piece or self.is_paused or self.game_over:
            return False
        t = self.current_piece['type']
        rotations = self.SHAPES[t]
        cur_rot = self.current_piece.get('rotation', 0)
        nxt_rot = (cur_rot + 1) % len(rotations) if direction == 'clockwise' else (cur_rot - 1) % len(rotations)
        nxt_shape = rotations[nxt_rot]
        for kx, ky in [(0, 0), (-1, 0), (1, 0), (-2, 0), (2, 0), (0, -1)]:
            nx, ny = self.current_piece['x'] + kx, self.current_piece['y'] + ky
            if not self.check_collision(nxt_shape, nx, ny):
                self.current_piece['rotation'] = nxt_rot
                self.current_piece['shape'] = nxt_shape
                self.current_piece['x'] = nx
                self.current_piece['y'] = ny
                return True
        return False

    def get_ghost_y(self) -> int:
        if not self.current_piece:
            return 0
        gy = self.current_piece['y']
        while not self.check_collision(self.current_piece['shape'], self.current_piece['x'], gy + 1):
            gy += 1
        return gy

    def lock_piece(self) -> None:
        if not self.current_piece:
            return
        for dx, dy in self.current_piece['shape']:
            ax, ay = self.current_piece['x'] + dx, self.current_piece['y'] + dy
            if 0 <= ax < self.cols and 0 <= ay < self.rows:
                self.grid[ay][ax] = self.current_piece['type']
        self.clear_lines()
        self.spawn_new_piece()

    def clear_lines(self) -> int:
        kept = [r for r in self.grid if any(c == 0 for c in r)]
        cleared = self.rows - len(kept)
        if cleared > 0:
            self.grid = [[0] * self.cols for _ in range(cleared)] + kept
            self.lines_cleared += cleared
            self.calculate_score(cleared)
        return cleared

    def calculate_score(self, cleared: int) -> None:
        pts = {1: 100, 2: 300, 3: 500, 4: 800}.get(cleared, cleared * 200)
        self.score += pts * self.level
        self.level = self.lines_cleared // 10 + 1

    def update(self) -> None:
        if self.is_paused or self.game_over:
            return
        if not self.move_piece(0, 1):
            self.lock_piece()
