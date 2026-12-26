from backend.pieces import King

def find_king(board, color):
    for r in range(8):
        for c in range(8):
            p = board.get(r, c)
            if isinstance(p, King) and p.color == color:
                return (r, c)
    return None

def is_in_check(board, color):
    king_pos = find_king(board, color)
    for r in range(8):
        for c in range(8):
            p = board.get(r, c)
            if p is not None and p.color != color:
                for m in board.pseudo_legal_moves(r, c):
                    if m.to_pos == king_pos:
                        return True
    return False

def legal_moves(board, row, col):
    piece = board.get(row, col)
    result = []
    for m in board.pseudo_legal_moves(row, col):
        board.apply(m)                       
        if not is_in_check(board, piece.color):
            result.append(m)                
        board.undo(m)                        
    return result

def all_legal_moves(board, color):
    moves = []
    for r in range(8):
        for c in range(8):
            p = board.get(r, c)
            if p is not None and p.color == color:
                moves.extend(legal_moves(board, r, c))
    return moves

def is_checkmate(board, color):
    return is_in_check(board, color) and not all_legal_moves(board, color)

def is_stalemate(board, color):
    return not is_in_check(board, color) and not all_legal_moves(board, color)