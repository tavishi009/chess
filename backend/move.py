class Move:
    def __init__(self, from_pos, to_pos, captured=None, promotion=None):
        self.from_pos = from_pos
        self.to_pos = to_pos
        self.captured = captured
        self.promotion = promotion         
        self.was_first_move = False
        self.original_piece = None        

    def __repr__(self):
        extra = f"={self.promotion}" if self.promotion else ""
        return f"{self.from_pos}->{self.to_pos}{extra}"