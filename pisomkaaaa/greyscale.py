from PIL import Image


pic = Image.open("lesik.jpg")
pixels = pic.load()


for y in range(pic.size[1]):  #x
    for x in range(pic.size[0]): #y
        temp = pixels[x, y]  #trojica
        seda = sum(temp) // 3
        pixels[x, y] = (seda, seda, seda)

#pre kazdy pixel priemer = rovnake farby

pic.show()