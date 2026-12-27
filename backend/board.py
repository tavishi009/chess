from backend.pieces import Rook, Knight, Bishop, Queen, King, Pawn
from backend.move import Move

PROMOTION_CLASSES = {"Queen": Queen, "Rook": Rook, "Bishop": Bishop, "Knight": Knight}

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
        if piece is None:
            return []               
        if isinstance(piece, Pawn):
            return self.pawn_moves(row, col)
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

    def pawn_moves(self, row, col):
        pawn = self.get(row, col)
        direction = -1 if pawn.color == "white" else 1
        moves = []

        r = row + direction
        if self.in_bounds(r, col) and self.get(r, col) is None:
            self._add_pawn_move(moves, (row, col), (r, col), pawn.color)

            r2 = row + 2 * direction
            if (not pawn.has_moved) and self.in_bounds(r2, col) and self.get(r2, col) is None:
                self._add_pawn_move(moves, (row, col), (r2, col), pawn.color)

        for dc in (-1, 1):
            r, c = row + direction, col + dc
            if self.in_bounds(r, c):
                target = self.get(r, c)
                if target is not None and target.color != pawn.color:
                    self._add_pawn_move(moves, (row, col), (r, c), pawn.color, target)

        return moves

    def _add_pawn_move(self, moves, frm, to, color, captured=None):
        last_row = 0 if color == "white" else 7
        if to[0] == last_row:
            for name in ("Queen", "Rook", "Bishop", "Knight"):
                moves.append(Move(frm, to, captured, promotion=name))
        else:
            moves.append(Move(frm, to, captured))

    def apply(self, move):
        fr, fc = move.from_pos
        tr, tc = move.to_pos
        piece = self.get(fr, fc)
        move.original_piece = piece
        move.was_first_move = not piece.has_moved
        if move.promotion:
            new_piece = PROMOTION_CLASSES[move.promotion](piece.color)
            new_piece.has_moved = True
            self.grid[tr][tc] = new_piece
        else:
            self.grid[tr][tc] = piece
        self.grid[fr][fc] = None
        piece.has_moved = True

    def undo(self, move):
        fr, fc = move.from_pos
        tr, tc = move.to_pos
        piece = move.original_piece             
        self.grid[fr][fc] = piece
        self.grid[tr][tc] = move.captured
        if move.was_first_move:
            piece.has_moved = False