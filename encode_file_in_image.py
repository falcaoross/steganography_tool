from PIL import Image

def encode_file_in_image(image_path, file_to_hide, output_path):
    with open(file_to_hide, 'r') as f:
        data = f.read()

    binary_data = ''.join([format(ord(i), '08b') for i in data])
    binary_data += '11111110'  # Delimiter (254) to mark end

    img = Image.open(image_path)
    img = img.convert('RGB')
    pixels = list(img.getdata())

    if len(binary_data) > len(pixels) * 3:
        raise ValueError("File too large to encode in this image.")

    encoded_pixels = []
    data_index = 0

    for pixel in pixels:
        r, g, b = pixel
        if data_index < len(binary_data):
            r = (r & ~1) | int(binary_data[data_index])
            data_index += 1
        if data_index < len(binary_data):
            g = (g & ~1) | int(binary_data[data_index])
            data_index += 1
        if data_index < len(binary_data):
            b = (b & ~1) | int(binary_data[data_index])
            data_index += 1
        encoded_pixels.append((r, g, b))

    img.putdata(encoded_pixels)
    img.save(output_path)
    print(f"[+] File encoded and saved to {output_path}")


# USAGE
if __name__ == "__main__":
    encode_file_in_image("cover.jpg", "matrix.bat", "encoded.png")
