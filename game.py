"""
Tic-Tac-Toe - A classic game built with Tkinter (no external dependencies).

Features:
- Two-player mode (X vs O)
- Win / draw detection
- Reset and play again
- Clean, colorful UI

Controls:
- Mouse click to place your mark
- R to reset the board
- ESC to quit
"""

import tkinter as tk
from tkinter import font as tkfont

# ── Constants ──────────────────────────────────────────────
# Colors
BG_COLOR = "#1c1c26"
CELL_BG = "#2a2a38"
X_COLOR = "#54a0ff"
O_COLOR = "#ff6384"
TEXT_COLOR = "#e6e6f0"

# ── Game State ─────────────────────────────────────────────
EMPTY = 0
X = 1
O = 2

WIN_COMBOS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),   # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),   # cols
    (0, 4, 8), (2, 4, 6),               # diagonals
]


class TicTacToe:
    """Core game logic."""

    def __init__(self):
        self.reset()

    def reset(self):
        self.board = [EMPTY] * 9
        self.current = X
        self.winner = None
        self.game_over = False

    def place(self, cell):
        """Try to place the current player's mark in *cell* (0-8)."""
        if self.game_over or self.board[cell] != EMPTY:
            return False
        self.board[cell] = self.current
        self._check_winner()
        if not self.game_over:
            self.current = O if self.current == X else X
        return True

    def _check_winner(self):
        for a, b, c in WIN_COMBOS:
            if self.board[a] != EMPTY and self.board[a] == self.board[b] == self.board[c]:
                self.winner = self.board[a]
                self.game_over = True
                return
        if EMPTY not in self.board:
            self.game_over = True  # draw


# ── GUI Application ────────────────────────────────────────
class TicTacToeApp:
    """Tkinter GUI for the Tic-Tac-Toe game."""

    def __init__(self):
        self.game = TicTacToe()

        self.root = tk.Tk()
        self.root.title("Tic-Tac-Toe")
        self.root.configure(bg=BG_COLOR)
        self.root.resizable(False, False)

        # Fonts
        self.mark_font = tkfont.Font(family="Segoe UI", size=48, weight="bold")
        self.status_font = tkfont.Font(family="Segoe UI", size=18, weight="bold")

        # Board frame
        self.board_frame = tk.Frame(self.root, bg=BG_COLOR)
        self.board_frame.pack(padx=10, pady=(10, 5))

        # Create 3x3 grid of buttons
        self.cells = []
        for row in range(3):
            for col in range(3):
                idx = row * 3 + col
                btn = tk.Button(
                    self.board_frame,
                    text="",
                    font=self.mark_font,
                    width=3,
                    height=1,
                    bg=CELL_BG,
                    fg=TEXT_COLOR,
                    activebackground=CELL_BG,
                    activeforeground=TEXT_COLOR,
                    bd=2,
                    relief="raised",
                    command=lambda i=idx: self.on_click(i),
                )
                btn.grid(row=row, column=col, padx=3, pady=3)
                self.cells.append(btn)

        # Status label
        self.status_label = tk.Label(
            self.root,
            text="",
            font=self.status_font,
            bg=BG_COLOR,
            fg=TEXT_COLOR,
        )
        self.status_label.pack(pady=(5, 10))

        # Reset button
        self.reset_btn = tk.Button(
            self.root,
            text="Reset (R)",
            font=tkfont.Font(family="Segoe UI", size=12),
            bg="#3a3a4a",
            fg=TEXT_COLOR,
            activebackground="#4a4a5a",
            activeforeground=TEXT_COLOR,
            bd=0,
            padx=20,
            pady=6,
            command=self.reset,
        )
        self.reset_btn.pack(pady=(0, 10))

        # Key bindings
        self.root.bind("<r>", lambda e: self.reset())
        self.root.bind("<R>", lambda e: self.reset())
        self.root.bind("<Escape>", lambda e: self.root.quit())

        self.update_ui()

    def on_click(self, idx):
        """Handle a cell click."""
        if self.game.place(idx):
            self.update_ui()

    def reset(self):
        """Reset the game board."""
        self.game.reset()
        self.update_ui()

    def update_ui(self):
        """Refresh the board and status display."""
        for idx, val in enumerate(self.game.board):
            btn = self.cells[idx]
            if val == X:
                btn.config(text="X", fg=X_COLOR, state="normal")
            elif val == O:
                btn.config(text="O", fg=O_COLOR, state="normal")
            else:
                btn.config(text="", fg=TEXT_COLOR, state="normal")

        # Update status
        if self.game.game_over:
            if self.game.winner == X:
                self.status_label.config(text="Player X wins!", fg=X_COLOR)
            elif self.game.winner == O:
                self.status_label.config(text="Player O wins!", fg=O_COLOR)
            else:
                self.status_label.config(text="It's a draw!", fg=TEXT_COLOR)
            # Disable remaining cells
            for btn in self.cells:
                btn.config(state="disabled")
        else:
            name = "X" if self.game.current == X else "O"
            color = X_COLOR if self.game.current == X else O_COLOR
            self.status_label.config(text=f"Player {name}'s turn", fg=color)

    def run(self):
        self.root.mainloop()


# ── Entry point ────────────────────────────────────────────
if __name__ == "__main__":
    app = TicTacToeApp()
    app.run()
