import drawsvg as draw

colourLight = "#f8dbff"
colourDark = "#9f50b3"

boardSize = 400

d = draw.Drawing(boardSize, boardSize)
d.append(draw.Rectangle(0, 0, boardSize, boardSize, fill=colourLight))
# d.save_svg("board.svg")

for i in range(0, 32):
    x = (i % 4) * boardSize/4
    y = (i // 4) * boardSize/8
    if (i // 4) % 2 == 1:
        x += boardSize/8
    d.append(draw.Rectangle(x, y, boardSize/8, boardSize/8, fill=colourDark))
d.save_svg("board.svg")