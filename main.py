from scripts.graphics import generateBoard, placePieces
from scripts.pgnHandler import PGN2FEN

pgn = open("game.pgn")
FENs = PGN2FEN(pgn)

generateBoard()

for i, FEN in enumerate(FENs):
    placePieces(FEN, f"boards/board-{i:03}.svg")