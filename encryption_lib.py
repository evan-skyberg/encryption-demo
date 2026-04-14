import hashlib

# Prints a binary representation of a single block
def debugPrint(block):
    for i in block:
        for j in i:
            if (j):
                print(1, end="")
            else:
                print(0, end="")
        print()
    print()

# Gets the vertical list (Top to bottom) of a 2D list.
def getYAxisList(listOfLists, listCoordinate):
    returnList = []
    for x in listOfLists:
        returnList.append(x[listCoordinate])
    return returnList

# Turns X-lists into Y-lists
def compileYAxisIntoXAxisLists(XAxisList):
    YAxisList = []
    for x in range(len(XAxisList)):
        YAxisList.append(getYAxisList(XAxisList, x))
    return YAxisList

# Rotato FASTER banana
def rotate(list, rotationFactor):
    return list[rotationFactor:] + list[:rotationFactor]

#go, g O
def reverseRotate(list, rotationFactor):
    return list[-rotationFactor:] + list[:-rotationFactor]

#Should be rotateX, as it rotates all the X-lists in the block
def rotateY(block, yCoordinate):
    # For ever *X*-list in the block (Stupid past-me)...
    for y in range(len(block)):
        # Rotate the X-list according to the distance between it and the Y-coordinate chosen.
        block[y] = rotate(block[y], y - yCoordinate)
    return block

# Should be rotateY, as it turns the block onto its X-axis before rotating it.
def rotateX(block, xCoordinate):
    # Return block
    rotatedBlock = []
    # Rotate the block
    for x in range(len(block)):
        rotatedBlock.append(getYAxisList(block, x))

    # For every *Y*-list in the block (Again, stupid past-me)...
    for x in range(len(rotatedBlock)):
        # Rotate the Y-list according to the distance between it and the X-coordinate chosen.
        rotatedBlock[x] = rotate(rotatedBlock[x], xCoordinate - x)
    return compileYAxisIntoXAxisLists(rotatedBlock)

# Reverse of the rotateY function
def rotateYReverse(block, yCoordinate):
    for y in range(len(block)):
        block[y] = reverseRotate(block[y], y - yCoordinate)
    return block

# Reverse of the rotateX function
def rotateXReverse(block, xCoordinate):
    rotatedBlock = []
    for x in range(len(block)):
        rotatedBlock.append(getYAxisList(block, x))
    for x in range(len(rotatedBlock)):
        rotatedBlock[x] = reverseRotate(rotatedBlock[x], xCoordinate - x)
    return compileYAxisIntoXAxisLists(rotatedBlock)

# Reverse-spins the entire block in both X and Y directions
def reverseRotateBlock(block, xCoordinate, yCoordinate):
    return rotateYReverse(rotateXReverse(block, xCoordinate), yCoordinate)

# Spins the entire block around the coordinates given.
def rotateBlock(block, xCoordinate, yCoordinate):
    return rotateX(rotateY(block, yCoordinate), xCoordinate)

# Generates a 3D list of Trues and Falses corresponding to a list of 2D blocks
def generateBlocks(inputString):
    blocks = []
    if (type(inputString) == bytes):
        inputString = inputString.decode()
    binaryString = "".join('{0:08b}'.format(ord(x), 'b') for x in inputString)
    paddedString = binaryString
    paddedList = []
    unformattedBlocks = []
    while (len(paddedString) % 256 != 0):
        paddedString = f"{paddedString}0"
    for i in paddedString:
        if (i == "1"):
            paddedList.append(True)
        else:
            paddedList.append(False)
    for i in range(0, len(paddedList), 256):
        unformattedBlocks.append(paddedList[i:i + 256])
    for blockToFormat in unformattedBlocks:
        finishedBlock = []
        for i in range(0, 256, 16):
            finishedBlock.append(blockToFormat[i:i + 16])
        blocks.append(finishedBlock)
    return blocks

# XORs the vertical axis.
def xorYAxis(block, subkey):
    for y in block:
        for x in range(len(y)):
            y[x] = subkey[x] ^ y[x]
    return block

# XORs the horizontal axis.
def xorXAxis(block, subkey):
    for y in range(len(block)):
        for x in range(len(block[y])):
            block[y][x] = subkey[y] ^ block[y][x]
    return block

# XORs both the horizontal and vertical axes.
def blockXOR(block, subkey):
    xorYAxis(block, subkey[0:16])
    xorXAxis(block, subkey[16:32])
    return block

# Converts hexadecimal to a 1D list of Trues and Falses
def hexToBin(hexString):
    if (hexString[1] == "x"):
        hexString = hexString[2:]
    integer = int(hexString, 16)
    buffer = format(integer, f"0>{len(hexString) * 4}b")
    returnList = []
    for i in buffer:
        if i == "1":
            returnList.append(True)
        else:
            returnList.append(False)
    return returnList

#Converts hexadecimal to an integer value
def hexToInt(hexString):
    return int(hexString, 16)

# Splits the key into 11 different parts:
# 0-7: XOR subkeys (single hex digit)
# 8-10: Spin subkeys (8 hex digits)
def subDivideKey(key):
    subkeyList = []
    if (key[1] == "x"):
        key = key[2:]
    for i in range(8):
        subkeyList.append(key[i:i + 1])
    for i in range(8, 32, 8):
        subkeyList.append(key[i:i + 8])
    return subkeyList

# Divides the hexadecimal ciphertext into a 3D list of hex values
def convertBlock(block):
    stringBuffer = ""
    for i in block:
        for j in i:
            if (j):
                stringBuffer = f"{stringBuffer}1"
            else:
                stringBuffer = f"{stringBuffer}0"
    hexOut = hex(int(stringBuffer, 2))[2:]
    while (len(hexOut) < 64):
        hexOut = f"0{hexOut}"
    return hexOut

# Splits the hexadecimal values into binary blocks of Trues and Falses
def hexToBlocks(hexadecimal):
    binBlocks = []
    for i in range(0, len(hexadecimal), 64):
        tempBlock = hexadecimal[i:i + 64]
        tempBinBlock = []
        for j in range(0, len(tempBlock), 4):
            tempBinBlock.append(hexToBin(tempBlock[j:j + 4]))
        binBlocks.append(tempBinBlock)
    return binBlocks

# Encrypts a string
def encryptString(message, key):
    finalBlocks = []
    for i in generateBlocks(message):
        subkeys = subDivideKey(key)
        i = blockXOR(i, hexToBin(subkeys[8]))
        i = rotateBlock(i, hexToInt(subkeys[0]), hexToInt(subkeys[1]))
        i = rotateBlock(i, hexToInt(subkeys[2]), hexToInt(subkeys[3]))
        i = blockXOR(i, hexToBin(subkeys[9]))
        i = rotateBlock(i, hexToInt(subkeys[4]), hexToInt(subkeys[5]))
        i = rotateBlock(i, hexToInt(subkeys[6]), hexToInt(subkeys[7]))
        i = blockXOR(i, hexToBin(subkeys[10]))
        key = hashlib.sha256(bytes.fromhex(key)).hexdigest()
        finalBlocks.append(i)
    returnString = ""
    for i in finalBlocks:
        returnString = f"{returnString}{convertBlock(i)}"
    return returnString

# Decrypts a string
def decryptString(message, key):
    blocks = hexToBlocks(message)
    finalResult = ""
    for i in blocks:
        subkeys = subDivideKey(key)
        i = blockXOR(i, hexToBin(subkeys[10]))
        i = reverseRotateBlock(i, hexToInt(subkeys[6]), hexToInt(subkeys[7]))
        i = reverseRotateBlock(i, hexToInt(subkeys[4]), hexToInt(subkeys[5]))
        i = blockXOR(i, hexToBin(subkeys[9]))
        i = reverseRotateBlock(i, hexToInt(subkeys[2]), hexToInt(subkeys[3]))
        i = reverseRotateBlock(i, hexToInt(subkeys[0]), hexToInt(subkeys[1]))
        i = blockXOR(i, hexToBin(subkeys[8]))
        for y in i:
            for x in y:
                if (x):
                    finalResult = f"{finalResult}1"
                else:
                    finalResult = f"{finalResult}0"
        key = hashlib.sha256(bytes.fromhex(key)).hexdigest()
    return ''.join(chr(int(finalResult[i*8:i*8+8],2)) for i in range(len(finalResult)//8))