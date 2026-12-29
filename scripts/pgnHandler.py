import chess.pgn
import chess.engine

pgn = open("game.pgn")
game = chess.pgn.read_game(pgn)
board = game.board()

print(board.fen())

for move in game.mainline_moves():
    board.push(move)
    print(board.fen())