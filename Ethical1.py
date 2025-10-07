from PIL import Image
import os

def embed_text():
    image_path = input("Enter the path to the image file: ").strip()
    if not os.path.exists(image_path):
        print("File not found.")
        return

    secret_text = input("Enter the text to hide: ").strip()
    if not secret_text:
        print("No text entered.")
        return

    img = Image.open(image_path)
    encoded = img.copy()
    width, height = img.size
    index = 0

    # Convert text to binary + include length
    binary_secret = ''.join(format(ord(i), '08b') for i in secret_text)
    binary_secret = format(len(binary_secret), '016b') + binary_secret  # prepend length bits

    for row in range(height):
        for col in range(width):
            if index < len(binary_secret):
                pixel = list(img.getpixel((col, row)))
                pixel[0] = pixel[0] & ~1 | int(binary_secret[index])  # modify LSB of red channel
                encoded.putpixel((col, row), tuple(pixel))
                index += 1
            else:
                break
        if index >= len(binary_secret):
            break

    save_path = os.path.splitext(image_path)[0] + "_stego.png"
    encoded.save(save_path)
    print(f"Text successfully embedded and saved as: {save_path}")


def extract_text():
    image_path = input("Enter the path to the stego image file: ").strip()
    if not os.path.exists(image_path):
        print("File not found.")
        return

    img = Image.open(image_path)
    width, height = img.size
    binary_data = ""

    for row in range(height):
        for col in range(width):
            pixel = img.getpixel((col, row))
            binary_data += str(pixel[0] & 1)

    msg_len = int(binary_data[:16], 2)
    data_bits = binary_data[16:16 + msg_len]

    secret_text = ""
    for i in range(0, len(data_bits), 8):
        byte = data_bits[i:i + 8]
        secret_text += chr(int(byte, 2))

    print(f"Extracted secret message: {secret_text}")


def main():
    print("=== Image Steganography (LSB Method) ===")
    print("1. Embed text into image")
    print("2. Extract text from image")
    print("3. Exit")

    choice = input("Enter your choice (1/2/3): ").strip()
    if choice == "1":
        embed_text()
    elif choice == "2":
        extract_text()
    elif choice == "3":
        print("👋 Exiting...")
    else:
        print("Invalid choice.")


if __name__ == "__main__":
    main()
