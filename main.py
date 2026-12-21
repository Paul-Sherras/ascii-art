from PIL import Image
im = Image.open("character-front-frame-01.webp")
print("Successfully loaded image")
print(f"Image size {im.size}")
print(im.format, im.size, im.mode)