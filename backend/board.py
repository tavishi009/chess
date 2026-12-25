from backend.pieces import Rook, Knight, Bishop, Queen, King, Pawn
from backend.move import Move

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

    def pseudo_legal_moves(self, row, col):
        piece = self.get(row, col)
        if piece is None or isinstance(piece, Pawn):
            return []                      

        moves = []
        max_steps = 7 if piece.slides else 1

        for dr, dc in piece.directions:
            for k in range(1, max_steps + 1):
                r, c = row + dr * k, col + dc * k
                if not self.in_bounds(r, c):
                    break                  
                target = self.get(r, c)
                if target is None:
                    moves.append(Move((row, col), (r, c)))     
                else:
                    if target.color != piece.color:
                        moves.append(Move((row, col), (r, c), target))  
                    break                   
        return moves