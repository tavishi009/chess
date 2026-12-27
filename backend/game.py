from backend.board import Board
from backend import rules

class Game:
    def __init__(self):
        self.board = Board()
        self.board.setup_start()
        self.turn = "white"
        self.history = []         

    def legal_moves_from(self, row, col):
        p = self.board.get(row, col)
        if p is None or p.color != self.turn:
            return []
        return rules.legal_moves(self.board, row, col)

    def make_move(self, from_pos, to_pos, promotion=None):
        choice = promotion or "Queen"           
        for m in self.legal_moves_from(*from_pos):
            if m.to_pos == to_pos and (m.promotion is None or m.promotion == choice):
                self.board.apply(m)
                self.history.append(m)
                self.turn = "black" if self.turn == "white" else "white"
                return True
        return False
    
    def undo(self):
        if not self.history:
            return False
        m = self.history.pop()                        
        self.board.undo(m)
        self.turn = "black" if self.turn == "white" else "white"
        return True

    def status(self):
        if rules.is_checkmate(self.board, self.turn):
            return "checkmate"
        if rules.is_stalemate(self.board, self.turn):
            return "stalemate"
        if rules.is_in_check(self.board, self.turn):
            return "check"
        return "playing"