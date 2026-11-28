#!/usr/bin/env python3
import tkinter as tk
from board import Board

class TetrisApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.canvas = tk.Canvas(root, width=440, height=600, bg='#111111', highlightthickness=0)
        self.canvas.pack()
        self.board = Board(300, 600)
        self.loop_id = None
        self.bind_keys()
        self.render_board()
        self.game_loop()

    def bind_keys(self) -> None:
        self.root.bind('<Left>', lambda e: self.action(lambda: self.board.move_piece(-1, 0)))
        self.root.bind('<Right>', lambda e: self.action(lambda: self.board.move_piece(1, 0)))
        self.root.bind('<Down>', lambda e: self.action(lambda: self.board.move_piece(0, 1)))
        self.root.bind('<Up>', lambda e: self.action(lambda: self.board.rotate_piece('clockwise')))
        self.root.bind('<space>', lambda e: self.action(self.hard_drop))
        self.root.bind('<p>', lambda e: self.toggle_pause())
        self.root.bind('<P>', lambda e: self.toggle_pause())
        self.root.bind('<r>', lambda e: self.restart())
        self.root.bind('<R>', lambda e: self.restart())

    def action(self, fn) -> None:
        fn()
        self.render_board()

    def hard_drop(self) -> None:
        while self.board.move_piece(0, 1):
            pass
        self.board.lock_piece()

    def toggle_pause(self) -> None:
        self.board.is_paused = not self.board.is_paused
        self.render_board()

    def restart(self) -> None:
        self.board = Board(300, 600)
        self.render_board()

    def game_loop(self) -> None:
        self.board.update()
        self.render_board()
        delay = max(100, 500 - (self.board.level - 1) * 40)
        self.loop_id = self.root.after(delay, self.game_loop)

    def draw_cell(self, x: int, y: int, color: str, outline: str = '#222222') -> None:
        self.canvas.create_rectangle(x * 30, y * 30, (x + 1) * 30, (y + 1) * 30, fill=color, outline=outline, width=2)

    def render_board(self) -> None:
        self.canvas.delete('all')
        self.canvas.create_rectangle(0, 0, 300, 600, fill='#000000', outline='#444444', width=2)
        for y in range(20):
            for x in range(10):
                cell = self.board.grid[y][x]
                if cell:
                    self.draw_cell(x, y, self.board.PIECE_COLORS.get(cell, '#888888'))
        if self.board.current_piece:
            cp = self.board.current_piece
            col = self.board.PIECE_COLORS[cp['type']]
            gy = self.board.get_ghost_y()
            for dx, dy in cp['shape']:
                self.canvas.create_rectangle((cp['x'] + dx) * 30 + 2, (gy + dy) * 30 + 2, (cp['x'] + dx + 1) * 30 - 2, (gy + dy + 1) * 30 - 2, outline=col, width=1)
            for dx, dy in cp['shape']:
                self.draw_cell(cp['x'] + dx, cp['y'] + dy, col)
        self.canvas.create_text(315, 20, text=f"SCORE\n{self.board.score}\n\nLINES\n{self.board.lines_cleared}\n\nLEVEL\n{self.board.level}", anchor='nw', font=('Courier', 13, 'bold'), fill='white')
        self.canvas.create_text(315, 230, text="NEXT", anchor='nw', font=('Courier', 12, 'bold'), fill='#AAAAAA')
        self.canvas.create_rectangle(315, 255, 425, 355, outline='#555555', width=1)
        if self.board.next_piece:
            np = self.board.next_piece
            ncol = self.board.PIECE_COLORS[np['type']]
            for dx, dy in np['shape']:
                self.canvas.create_rectangle(325 + dx * 22, 275 + dy * 22, 325 + (dx + 1) * 22, 275 + (dy + 1) * 22, fill=ncol, outline='#222222')
        self.canvas.create_text(315, 385, text="Arrows: Move\nUp: Rotate\nSpace: Drop\nP: Pause\nR: Restart", anchor='nw', font=('Courier', 10), fill='#888888')
        if self.board.is_paused:
            self.canvas.create_text(150, 300, text="PAUSED", font=('Courier', 26, 'bold'), fill='yellow')
        elif self.board.game_over:
            self.canvas.create_text(150, 300, text="GAME OVER\nPress R", justify='center', font=('Courier', 22, 'bold'), fill='red')

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Tetris Game")
    app = TetrisApp(root)
    root.mainloop()
