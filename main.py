'''
QR Code Generator Script
------------------------
This script generates a QR code image from a given data string (e.g., a URL)
and saves it to a PNG file with a timestamped filename.

'''

import qrcode
import time

# Get the current local time as a struct_time object
now = time.localtime()

# Format the current time as a compact, filesystem-safe string
# Example: "20251111110530" (YYYYMMDDHHMMSS)
timestamp = time.strftime('%Y%m%d%H%M%S', now)

# Data to be encoded in the QR code
data = 'http://example.com'

# Generate the QR code image from the data
img = qrcode.make(data)

# Build a unique filename using the formatted timestamp
file_name = f'qr_code_{timestamp}.png'

# Save the generated QR code as a PNG image file
img.save(file_name)

# Confirm to the user that the process completed successfully
print(f'QR code generated and saved as {file_name}')