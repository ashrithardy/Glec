import qrcode

# URL of your Vercel-deployed website
url = "https://loc8-ashritha-s-projects-16827b51.vercel.app/"

# Create QRCode object
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,
    border=4,
)

# Add data to the QRCode object
qr.add_data(url)
qr.make(fit=True)

# Create an image from the QR Code instance
img = qr.make_image(fill='black', back_color='white')

# Save the image
img.save("vercel_qrcode.png")

print("QR code generated and saved as vercel_qrcode.png")
