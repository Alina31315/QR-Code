import qrcode

data = "https://www.youtube.com/@Najafi-Anonymous"
img = qrcode.make(data)
img.save("qrcode.png")

print("  QR code saved as qrcode.png")
