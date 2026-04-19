import qrcode

def generate_qr():
    print("=== QR Code Generator ===")
    
    data = input("Enter URL or text: ")
    filename = input("Enter file name (without .png): ")

    qr = qrcode.QRCode(
        version=1,
        box_size=10,
        border=5
    )

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill="black", back_color="white")
    img.save(filename + ".png")

    print("YourQR Code generated successfully!")

generate_qr()
