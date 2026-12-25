from backend.pieces import Rook, Knight, Bishop, Queen, King, Pawn

class Board:
    def __init__(self):
        self.grid = [[None for _ in range(8)] for _ in range(8)]

    def in_bounds(self, row, col):
        return 0 <= row < 8 and 0 <= col < 8

    def get(self, row, col):
        return self.grid[row][col]

    def place(self, piece, row, col):
        self.grid[row][col] = piece

    def setup_start(self):
        back_rank = [Rook, Knight, Bishop, Queen, King, Bishop, Knight, Rook]
        for color, back_row, pawn_row in [("black", 0, 1), ("white", 7, 6)]:
            for col in range(8):
                self.place(back_rank[col](color), back_row, col)
                self.place(Pawn(color), pawn_row, col)

    def __str__(self):
        lines = []
        for row in self.grid:
            lines.append(" ".join(str(p) if p else "." for p in row))
        return "\n".join(lines)