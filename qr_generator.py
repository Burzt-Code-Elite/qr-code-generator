import qrcode

def generate_qr_code(text, filename):
    qr = qrcode.QRCode()
    qr.add_data(text)
    qr.make()
    img = qr.make_image()
    img.save(filename + ".png")
    print(f"QR code saved as {filename}.png")

def get_user_input():
    text = input("Enter text for QR code: ")
    filename = input("Enter filename (without .png): ")
    return text, filename

if __name__ == "__main__":
    print("🔗 QR Code Generator")
    print("Convert any text into a scannable QR code!")
    print()
    text, filename = get_user_input()
    generate_qr_code(text, filename)
    print("✅ Done! Scan your QR code with any phone camera.")