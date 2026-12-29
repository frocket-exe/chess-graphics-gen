import chess.pgn
import chess.engine

# pgn = open("game.pgn")

def PGN2FEN(pgn):
    FENs = []
    game = chess.pgn.read_game(pgn)
    board = game.board()

    FENs.append(board.fen())

    for move in game.mainline_moves():
        board.push(move)
        FENs.append(board.fen())

    return FENs