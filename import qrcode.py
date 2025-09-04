import qrcode
from PIL import Image

# create a QR code instance
qr = qrcode.QRCode(version=1, box_size=10, border=5)

# add data to the QR code
data = "https://www.linkedin.com"
qr.add_data(data)

# generate the QR code
qr.make(fit=True)

# create an image from the QR code instance
img = qr.make_image(fill_color="black", back_color="white")

# save the QR code image
img.save("qrcode.png")
import qrcode

# create a QR code instance
qr = qrcode.QRCode(version=1, box_size=10, border=5)

# add data to the QR code
data = "https://www.linkedin.com"
qr.add_data(data)

# generate the QR code
qr.make(fit=True)

# create an image from the QR code instance
img = qr.make_image(fill_color="black", back_color="blue")

# save the QR code image
img.save("qrcode.png")
