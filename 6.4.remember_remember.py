from pathlib import Path


def remember_remember(image_path):
    """Decode a hidden message from a black-pixel image."""
    image_path = Path(image_path)
    try:
        import PIL.Image as Image
    except ImportError as exc:
        raise RuntimeError("Pillow is required to read this image") from exc

    image = Image.open(image_path)
    pixels = image.load()
    width, height = image.size

    message_chars = []

    for column in range(width):
        for row in range(height):
            pixel = pixels[column, row]
            if pixel[0] == 0 and pixel[1] == 0 and pixel[2] == 0:
                message_chars.append(chr(row))
                break

    return "".join(message_chars)


if __name__ == '__main__':
    print(remember_remember('python-self-learning-CohenShirel/src/code.png'))
