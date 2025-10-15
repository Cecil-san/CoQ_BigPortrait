from PIL import Image

img = Image.open (r'arconaut.bmp')
imgData = img.load()

width, height = img.size

def discerncolor(r, g, b):
    colorhex = rgb_to_hex(r, g, b)

    if colorhex == "#a64a2e":
        return 'r'
    elif colorhex == "#d74200":
        return 'R'
    elif colorhex == "#f15f22":
        return 'o'
    elif colorhex == "#e99f10":
        return 'O'
    elif colorhex == "#98875f":
        return 'w'
    elif colorhex == "#cfc041":
        return 'W'
    elif colorhex == "#009403":
        return 'g'
    elif colorhex == "#00c420":
        return 'G'
    elif colorhex == "#0048bd":
        return 'b'
    elif colorhex == "#0096ff":
        return 'B'
    elif colorhex == "#40a4b9":
        return 'c'
    elif colorhex == "#77bfcf":
        return 'C'
    elif colorhex == "#b154cf":
        return 'm'
    elif colorhex == "#da5bd6":
        return 'M'
    elif colorhex == "#0f3b3a":
        return 'k'
    elif colorhex == "#155352":
        return 'K'
    elif colorhex == "#b1c9c3":
        return 'y'
    elif colorhex == "#ffffff":
        return 'Y'    
    else:
        return 'k'  #I think this is same as the background
    

def rgb_to_hex(r, g, b):
    return '#{:02x}{:02x}{:02x}'.format(r, g, b)

with open(r'imgtext.txt', 'w', encoding='utf-8') as file:
    for y in range(height):

        for x in range(width):
            r, g, b, a = imgData[x,y]
            print(r, g, b)
            
            charColor = discerncolor(r, g, b)

            dump = '{{{{|&{0}█}}}}'.format(charColor)
            print(charColor)
            
            #dump = f"{r, g, b}" + "\t"
            file.write(dump)
            
        file.write("\n")
