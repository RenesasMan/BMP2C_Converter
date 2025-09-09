#



import glob
import os
from idlelib.browser import file_open
import sys
import binascii
import struct
import pathlib

def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.

def bmp2C(fileName, fileout):
    f = open(fileName, 'rb')
    read_data = f.read()
    f.close()
    print("\r\n", fileName)
    print("full header hex", binascii.hexlify(read_data[0:0x3E]))
    contents = bytearray(read_data)

    # get file size
    header_data = [contents[2], contents[3], contents[4], contents[5]]
    fileSize = struct.unpack("I", bytearray(header_data))[0]
    print("File Size:", fileSize)

    # Get the header offset amount
    data = [contents[10], contents[11], contents[12], contents[13]]
    offset = struct.unpack("I", bytearray(data))
    print("Offset:", offset[0])

    #Get the number of colors used
    data = [contents[46], contents[47], contents[48], contents[49]]
    colorsUsed = struct.unpack("I", bytearray(data))
    print("Number of colors used:", colorsUsed[0])

    # Create color definition array and init the array of color values
    colorIndex = bytearray(colorsUsed[0])
    for i in range(colorsUsed[0]):
        colorIndex.append(0)

    # Assign the colors to the array
    startOfDefinitions = 54
    for i in range(colorsUsed[0]):
        colorIndex[i] = contents[startOfDefinitions + (i * 4)]

    arraySize = int((len(contents) - offset[0]) / 8);
    myPath = pathlib.Path(fileName)
    arrayName = myPath.stem
    myGraphic = arrayName
    #TODO replace illegal characters with '_'
    outputString = "\r\n\r\nconst unsigned char " + myGraphic + "[" + str(arraySize) + "] = {" + '\r'

    # Start coverting spots to values
    # Start at the offset and go to the end of the file
    for i in range(offset[0], fileSize, 1):
        data = contents[i]

        # Add this value to the string
        outputString += hex(data) + ", "

        # Break the array into a new line every 8 entries
        if (i-offset[0] +1) % 16 == 0:
            outputString += '\r'

    outputString = outputString[:-3]
    outputString += '};'

    # print(fileout + "\r\n" + outputString)  #debug only
    # Write outputString to File, according to FileName and FileOut
    print('test')

    try:
        file_session = open(fileout, 'a')
        file_session.write(outputString)
        file_session.close()
    except:
        pass


    #if the file exists, append it


# def readBMPHeader()

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    # print_hi('PyCharm')

    #if no directory exists, create it
    try:
        os.mkdir('output')
    except:
        pass

    try:
        os.mkdir('output/bg_assets')
    except:
        pass

    try:
        os.mkdir('output/font_assets')
    except:
        pass

    try:
        os.mkdir('output/icon_assets')
    except:
        pass

    # store array of .bmp file names in the BitMapAssets//bg_assets folder
    myBGAssets = glob.glob("BitMapAssets\\bg_assets\\*.bmp")
    # delete or rename old file
    try:
        os.remove("output\\bg_assets\\bg_assets.c")
    except:
        pass
        # for loop to print the names and header for each file
    for BGAsset in myBGAssets:
        # print(BGAsset)
        bmp2C(BGAsset, "output\\bg_assets\\bg_assets.c")

    # store array of .bmp file names in the BitMapAssets//font_assets folder
    myFontAssets = glob.glob("BitMapAssets\\font_assets\\*.bmp")
    try:
        os.remove("output\\font_assets\\font_assets.c")
    except:
        pass
    for fontAsset in myFontAssets:
        # print(fontAsset)
        bmp2C(fontAsset, "output\\font_assets\\font_assets.c")

    # store array of .bmp file names in the BitMapAssets//icon_assets folder
    myIconFileList = glob.glob("BitMapAssets\\icon_assets\\*.bmp")
    try:
        os.remove("output\\icon_assets\\icon_assets.c")
    except:
        pass
    for iconAsset in myIconFileList:
        # print(iconAsset)
        bmp2C(iconAsset, "output\\icon_assets\\icon_assets.c")

