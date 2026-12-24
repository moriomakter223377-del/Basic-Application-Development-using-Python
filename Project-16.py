import qrcode
import barcode
from barcode.writer import ImageWriter

qr = qrcode.make("Moriom Akter")
qr.save("moriom_qr.png")

code = barcode.get(
    "code128",
    "1234567890",
    writer=ImageWriter()
)

code.save("moriom_barcode")

print("QR Code and Barcode Created")