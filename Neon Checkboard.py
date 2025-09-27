from PIL import Image, ImageDraw

# Criar uma imagem preta de 400x400 pixels
img = Image.new("RGB", (400, 400), "black")
d = ImageDraw.Draw(img)

# Desenhar retângulos ciano em um padrão de grade
for y in range(0, 400, 50):
    for x in range(0, 400, 50):
        if (x + y) // 50 % 2 == 0:
            d.rectangle([x, y, x + 50, y + 50], fill=(0, 255, 255))

# Mostrar a imagem
img.show()
