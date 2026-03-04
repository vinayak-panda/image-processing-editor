import numpy as np
from PIL import Image
import os

OUTPUT_FOLDER = "static/processed"


def process_image(path, operation, brightness, angle, width, height):

    img = Image.open(path)
    arr = np.array(img).astype(np.int16)

    if operation == "gray":

        gray = np.mean(arr, axis=2)
        arr = np.stack((gray,)*3, axis=-1)

    elif operation == "negative":

        arr = 255 - arr

    elif operation == "brightness":

        arr = arr + brightness

    elif operation == "flip":

        arr = arr[:, ::-1]

    elif operation == "rotate":

        img = Image.fromarray(arr.astype(np.uint8))
        img = img.rotate(angle)
        arr = np.array(img)

    elif operation == "resize":

        img = Image.fromarray(arr.astype(np.uint8))
        img = img.resize((width, height))
        arr = np.array(img)

    arr = np.clip(arr, 0, 255)
    arr = arr.astype(np.uint8)

    result = Image.fromarray(arr)

    if not os.path.exists(OUTPUT_FOLDER):
        os.makedirs(OUTPUT_FOLDER)

    output_path = os.path.join(OUTPUT_FOLDER, "result.jpg")

    result.save(output_path)

    return output_path


# IMAGE COMPRESSION
def compress_image(path, quality):

    img = Image.open(path)

    output = "static/processed/compressed.jpg"

    img.save(output, optimize=True, quality=quality)

    return output


# IMAGE METADATA
def get_metadata(path):

    img = Image.open(path)

    width, height = img.size
    format = img.format

    size = os.path.getsize(path) / 1024

    metadata = {
        "width": width,
        "height": height,
        "format": format,
        "size": round(size, 2)
    }

    return metadata