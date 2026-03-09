from PIL import Image, ImageDraw

def generate_output_capture():

    img = Image.new("RGB", (600, 300), color=(0, 0, 0))
    draw = ImageDraw.Draw(img)

    draw.text((50, 120), "Program Output: Success", fill=(0, 255, 0))

    path = "storage/outputs/output.png"

    img.save(path)

    return path