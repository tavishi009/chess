class Piece:
    slides = False
    directions = []
    letter = ""

    def __init__(self, color):
        self.color = color
        self.has_moved = False

    def __repr__(self):
        return self.letter if self.color == "white" else self.letter.lower()

class Pawn(Piece):
    letter = "P"

class Rook(Piece):
    slides = True
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    letter = "R"

class Knight(Piece):
    slides = False
    directions = [(2, 1), (2, -1), (-2, 1), (-2, -1), (1, 2), (1, -2), (-1, 2), (-1, -2)]
    letter = "N"                

class Bishop(Piece):
    slides = True
    directions = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
    letter = "B"

class Queen(Piece):
    slides = True
    directions = Rook.directions + Bishop.directions
    letter = "Q"    

class King(Piece):
    slides = False
    directions = Rook.directions + Bishop.directions
    letter = "K"    