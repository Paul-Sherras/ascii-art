from PIL import Image

im = Image.open("character-front-frame-01.webp").convert("RGB")
print("Successfully loaded image")
print(f"Original size: {im.size[0]} x {im.size[1]}")

target_width = 100
aspect_ratio = im.size[1] / im.size[0]
target_height = int(target_width * aspect_ratio * 0.55)
im = im.resize((target_width, target_height))

print(f"Resized to: {im.size[0]} x {im.size[1]}")

pixel_matrix = []
for y in range(im.size[1]):
    row = []
    for x in range(im.size[0]):
        row.append(im.getpixel((x, y)))
    pixel_matrix.append(row)

luminosity_matrix = []
for x in range(len(pixel_matrix)):
    luminosity_row = []
    for y in range(len(pixel_matrix[x])):
        pixel = pixel_matrix[x][y]
        luminosity_row.append((pixel[0] + pixel[1] + pixel[2]) / 3)
    luminosity_matrix.append(luminosity_row)

char = "`^\",:;Il!i~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"
max_index = len(char) - 1

ascii_matrix = []
for x in range(len(luminosity_matrix)):
    ascii_row = []
    for y in range(len(luminosity_matrix[x])):
        index = int((luminosity_matrix[x][y] / 255) * max_index)
        ascii_row.append(char[index])
    ascii_matrix.append(ascii_row)

for row in ascii_matrix:
    print("".join(row))