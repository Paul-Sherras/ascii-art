from PIL import Image
im = Image.open("character-front-frame-01.webp")
print("Successfully loaded image")

print(f"Image size {im.size[0]} x {im.size[1]}")
print(im.format, im.size, im.mode)

pixel_matrix = []

for y in range(im.size[1]):
    row = []
    for x in range(im.size[0]):
        row.append(im.getpixel((x, y)))
    pixel_matrix.append(row)

print(pixel_matrix)