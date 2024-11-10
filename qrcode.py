import qrcode
import os

# Replace the URL with your project's URL
project_url = "https://github.com/aksharardy/Loc8.git"

# Create a QRCode object
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,
    border=4,
)

# Add data to the QRCode object
qr.add_data(project_url)
qr.make(fit=True)

# Create an image from the QR Code instance
img = qr.make_image(fill='black', back_color='white')

# Get the current directory and save the image there
current_directory = os.path.dirname(os.path.abspath(__file__))
image_path = os.path.join(current_directory, "project_qrcode.png")

# Save the image
img.save(image_path)

print(f"QR code generated and saved as {image_path}")
