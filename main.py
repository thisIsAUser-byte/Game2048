from cmu_graphics import *
app.background = 'lightCyan'
app.gameOver = False
import random

tiles = []
blocks = [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None]
score = Label(0, 370, 30, size=20)
endGroup = Group(
    Rect(75, 75, 250, 210, fill='cornSilk', border='brown', borderWidth=12),
    Label('Game Over', 200, 150, size=40, bold=True),
    Label('Press r to restart', 200, 200, size=15))
endGroup.visible = False
app.scoreLabel = Label(0, 200, 175, size=15, visible=False)
colors = ['white', 'whiteSmoke', 'snow', 'lightSalmon', 'salmon', 'crimson', 'red', 'lightGoldenRodYellow', 'lemonChiffon', 'khaki', 'gold', 'yellow', 'darkKhaki', 'paleGreen', 'lightGreen', 'yellowGreen', 'chartReuse', 'springGreen', 'lawnGreen', 'limeGreen', 'olive', 'darkOliveGreen', 'purple', 'darkMagenta']
numbers = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192, 16384, 32768, 65536, 131072, 262144, 524288, 1048576, 2097152, 4194304]
for i in range(0, 4):
    for j in range(0, 4):
        tile = Rect(50+60*i, 50+60*j, 60, 60, fill='lightGray', border='gray', borderWidth=2)
        tile.taken = False
        tiles.append(tile)
temp1 = -1
temp2 = -1
for i in range(2):
    xRand = random.randint(0, 3)
    while(xRand == temp1): xRand = random.randint(0, 3)
    temp1 = xRand
    yRand = random.randint(0, 3)
    while(yRand == temp2): yRand = random.randint(0, 3)
    temp2 = yRand
    firstBlock = Rect(52+60*xRand, 52+60*yRand, 55, 55, fill=colors[0])
    tiles[4*yRand+xRand].taken=True
    twoObjs = Group(firstBlock, Label(1, firstBlock.centerX, firstBlock.centerY, size=10))
    blocks[4*yRand + xRand] = twoObjs

def moveBlocks(key):
    score.value += 1
    if key == 'left' or key=='a':
        for i in range(0, len(blocks)):
            if blocks[i] != None:
                while i % 4 > 0 and (not tiles[i-1].taken or (blocks[i-1] != None and blocks[i-1].children[1].value == blocks[i].children[1].value)):
                    blocks[i].centerX -= 60
                    if blocks[i-1] != None:
                        mergeBlocks(i-1, i)
                    else:
                        blocks[i-1] = blocks[i]
                    blocks[i] = None
                    tiles[i].taken = False
                    i -= 1
                    tiles[i].taken = True
    elif key == 'up' or key=='w':
        for i in range(0, len(blocks)):
            if blocks[i] != None:
                while i > 3 and (not tiles[i-4].taken or (blocks[i-4] != None and blocks[i-4].children[1].value == blocks[i].children[1].value)):
                    blocks[i].centerY -= 60
                    if blocks[i-4] != None:
                        mergeBlocks(i-4, i)
                    else:
                        blocks[i-4] = blocks[i]
                    blocks[i] = None
                    tiles[i].taken = False
                    i -= 4
                    tiles[i].taken = True
    elif key == 'down' or key == 's':
        for i in range(0, len(blocks)):
            if blocks[i] != None:
                while i < 12 and (not tiles[i+4].taken or (blocks[i+4] != None and blocks[i+4].children[1].value == blocks[i].children[1].value)):
                    blocks[i].centerY += 60
                    if blocks[i+4] != None:
                        mergeBlocks(i+4, i)
                    else:
                        blocks[i+4] = blocks[i]
                    blocks[i] = None
                    tiles[i].taken = False
                    i += 4
                    tiles[i].taken = True
    elif key == 'right' or key == 'd':
        for i in range(0, len(blocks)):
            if blocks[i] != None:
                while i % 4 < 3 and (not tiles[i+1].taken or (blocks[i+1] != None and blocks[i+1].children[1].value == blocks[i].children[1].value)):
                    blocks[i].centerX += 60
                    if blocks[i+1] != None:
                        mergeBlocks(i+1, i)
                    else:
                        blocks[i+1] = blocks[i]
                    blocks[i] = None
                    tiles[i].taken = False
                    i += 1
                    tiles[i].taken = True

def mergeBlocks(pos1, pos2):
    blocks[pos2].visible = False
    blocks[pos2] = None
    blocks[pos1].visible = False
    blocks[pos1] = Group(Rect(blocks[pos1].centerX-27.5, blocks[pos1].centerY-27.5, 55, 55, fill=colors[1]), Label(2*blocks[pos1].children[1].value, blocks[pos1].centerX, blocks[pos1].centerY, size=10))
    score.value += 2*blocks[pos1].children[1].value

def checkIfEnd():
    endCount = 0
    for i in range (0, len(blocks)):
        if blocks[i] != None:
            endCount += 1
    if endCount == 16:
        endGroup.visible=True
        endGroup.toFront()
        app.scoreLabel.visible = True
        app.scoreLabel.value = 'Final Score: ' + str(score.value)
        app.gameOver = True
def onKeyPress(key):
    if not app.gameOver and (key == 'w' or key == 'up' or key == 's' or key == 'down' or key == 'a' or key == 'left' or key == 'right' or key == 'd'):
        moveBlocks(key)
        xRand = random.randint(0, 3)
        yRand = random.randint(0, 3)
        while tiles[4*yRand + xRand].taken and not app.gameOver:
            xRand = random.randint(0, 3)
            yRand = random.randint(0, 3)
            checkIfEnd()
        if not app.gameOver:
            tiles[4*yRand + xRand].taken = True
            blocks[4*yRand + xRand] = Group(Rect(52+60*xRand, 52+60*yRand, 55, 55, fill=colors[0]), Label(1, 77.5+60*xRand, 77.5+60*yRand, size=10))
    elif app.gameOver and key == 'r':
        app.gameOver = False
        Rand1 = random.randint(0, 15)
        Rand2 = random.randint(0, 15)
        while Rand2 == Rand1:
            Rand2 = random.randint(0, 15)
        for i in range (0, len(blocks)):
            if i != Rand1 and i != Rand2:
                blocks[i].visible = False
                blocks[i] = None
                tiles[i].taken = False
            else:
                blocks[i].children[1].value = 1
                blocks[i].children[0].fill = 'white'
        score.value = 0
        endGroup.visible = False
        app.scoreLabel.visible = False
cmu_graphics.run()