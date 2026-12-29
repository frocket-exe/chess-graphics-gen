import drawsvg as draw

colourLight = "#f8dbff"
colourDark = "#9f50b3"

boardSize = 400
d = draw.Drawing(boardSize, boardSize)

FEN = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"

def generateBoard():
    d.append(draw.Rectangle(0, 0, boardSize, boardSize, fill=colourLight))

    for i in range(0, 32):
        x = (i % 4) * boardSize/4
        y = (i // 4) * boardSize/8
        if (i // 4) % 2 == 1:
            x += boardSize/8
        d.append(draw.Rectangle(x, y, boardSize/8, boardSize/8, fill=colourDark))
    d.save_svg("board.svg")

def placePieces(FEN):
    FEN = FEN.split(" ")[0]
    rows = FEN.split("/")
    for i, row in enumerate(rows):
        print(f"Row {i}: {row}")
    # d.append(draw.Image(0, 0, 50, 50, path="pieces/wikiCC/k.svg", embed=True))
    # d.save_svg("board_01.svg")


# generateBoard()
placePieces(FEN)