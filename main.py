

from cmu_graphics import *

import random



app.background = 'lightCyan'

tiles = []
blocks = [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None]
score = Label(0, 370, 30, size=20)
colors = ['snow', 'whiteSmoke', 'lightSalmon', 'salmon', 'crimson', 'red', 'lightGoldenRodYellow', 'lemonChiffon', 'khaki', 'gold', 'yellow', 'darkKhaki', 'paleGreen', 'lightGreen', 'yellowGreen', 'chartReuse', 'springGreen', 'lawnGreen', 'limeGreen', 'olive', 'darkOliveGreen']
numbers = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192, 16384, 32768, 65536, 131072, 262144, 524288, 1048576]

for i in range(0,4):
    for j in range(0,4):
        tile = Rect(50+60*j, 50+60*i, 60, 60, fill='lightGray', border='gray', borderWidth=2)
        tile.taken = False
        tiles.append(tile)
temp1 = -1
temp2 = -1
for i in range(2):
    xRand = random.randint(0, 3)
    while xRand == temp1: xRand = random.randint(0, 3)
    temp1 = xRand
    yRand = random.randint(0, 3)
    while yRand == temp2: yRand = random.randint(0, 3)
    temp2 = yRand
    tiles[4*yRand+xRand].taken=True
    firstBlock = Rect(52 + 60 * xRand, 52 + 60 * yRand, 55, 55, fill=colors[0])
    twoObjs = Group(firstBlock, Label(2, firstBlock.centerX, firstBlock.centerY, size=20))
    blocks[4*yRand + xRand] = twoObjs

def moveBlocks(key):
    if key == 'up' or key == 'w':
        for i in range(0, len(blocks)):
            if blocks[i] != None:
                while i > 3 and not tiles[i-4].taken:
                    blocks[i].centerY -= 60
                    blocks[i-4] = blocks[i]
                    blocks[i] = None
                    tiles[i].taken = False
                    i -= 4
                    tiles[i].taken = True
    elif key == 'down' or key == 's':
        for i in range(0, len(blocks)):
            if blocks[i] != None:
                while i < 12 and not tiles[i+4].taken:
                    blocks[i].centerY += 60
                    blocks[i+4] = blocks[i]
                    blocks[i] = None
                    tiles[i].taken = False
                    i += 4
                    tiles[i].taken = True
    elif key == 'left' or key == 'a':
        for i in range(0, len(blocks)):
            if blocks[i] != None:
                while i % 4 > 0 and not tiles[i-1].taken:
                    blocks[i].centerX -= 60
                    blocks[i-1] = blocks[i]
                    blocks[i] = None
                    tiles[i].taken = False
                    i -= 1
                    tiles[i].taken = True
    elif key == 'right' or key == 'd':
        for i in range(0, len(blocks)):
            if blocks[i] != None:
                while i % 4 < 3 and not tiles[i+1].taken:
                    blocks[i].centerX += 60
                    blocks[i+1] = blocks[i]
                    blocks[i] = None
                    tiles[i].taken = False
                    i += 1
                    tiles[i].taken = True
    score.value += 2
def mergeBlocks(number):
    for i in range (0, len(blocks)-1):
        for j in range(i+1, len(blocks)-1):
            if blocks[i].centerX == blocks[j].centerX and blocks[i].centerY == blocks[j].centerY and blocks[i].children[1].value == blocks[j].children[1].value:
                aBlock = blocks.pop(i)
                aBlock.visible=False
                blocks.pop(j-1).visible=False
                aLabel = Label(2*number, aBlock.centerX, aBlock.centerY, size=20)
                secondBlock = Rect(aBlock.centerX-27.5, aBlock.centerY-27.5, 55, 55)
                for tile in tiles:
                    if tile.centerX == secondBlock.centerX:
                        tile.taken = True
                blocks[i] = Group(secondBlock, aLabel)
                for k in range(0, len(numbers)-1):
                    if numbers[k] == number:
                        secondBlock.fill = colors[k]
                score.value += 2*number
def onKeyPress(key):
    moveBlocks(key)
cmu_graphics.run()