import drawsvg as draw

colourLight = "#f8dbff"
colourDark = "#9f50b3"

boardSize = 400
d = draw.Drawing(boardSize, boardSize)

FEN = "r1b2rk1/pp2n1pp/5p2/3p4/2n3N1/2P1P3/P4PPP/2KR1B1R b - - 0 15"

def generateBoard():
    d.append(draw.Rectangle(0, 0, boardSize, boardSize, fill=colourDark))

    for i in range(0, 32):
        x = (i % 4) * boardSize/4
        y = (i // 4) * boardSize/8
        if (i // 4) % 2 == 1:
            x += boardSize/8
        d.append(draw.Rectangle(x, y, boardSize/8, boardSize/8, fill=colourLight))
    return d

def placePieces(FEN, outPath="boardFEN.svg"):
    boardSvg = generateBoard()
    FEN = FEN.split(" ")[0]
    rows = FEN.split("/")
    for i, row in enumerate(rows):
        x = 0
        y = i*boardSize/8
        for j, piece in enumerate(row):
            if piece.isnumeric():
                x += int(piece)*boardSize/8
            else:
                iconName = piece.lower()
                if piece.lower() == piece:
                    iconName += "d"
                else:
                    iconName += "l"
                print(f"Place {iconName} at x={x} y={y}")
                boardSvg.append(draw.Image(x, y, boardSize/8, boardSize/8, path=f"pieces/wikiCC/{iconName}.svg", embed=True))
                x += boardSize/8
    d.save_svg(outPath)


# generateBoard()
# placePieces(FEN)