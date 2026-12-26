class Move:
    def __init__(self, from_pos, to_pos, captured=None):
        self.from_pos = from_pos    
        self.to_pos = to_pos        
        self.captured = captured    
        self.was_first_move = False

    def __repr__(self):
        return f"{self.from_pos}->{self.to_pos}"