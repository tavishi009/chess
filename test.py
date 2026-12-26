from backend.game import Game

g = Game()
print(g.make_move((6, 4), (4, 4)))   # e4: True
print(g.make_move((6, 4), (5, 4)))   # white again: False (not white's turn / piece gone)
print(g.make_move((1, 4), (3, 4)))   # black e5: True
g.undo()
print(g.turn)                         # black
print(g.status())                     # playing

# Fool's mate: black should be able to checkmate white
g = Game()
for f, t in [((6,5),(5,5)), ((1,4),(3,4)), ((6,6),(4,6)), ((0,3),(4,7))]:
    print(g.make_move(f, t))
print(g.status())                     # checkmate
print(g)                              # (add __str__ later, or print(g.board))