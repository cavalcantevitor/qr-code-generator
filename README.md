# Python QR Code Generator Script

## Description

This Python script generates a **QR code image** from a given data string (for example, a URL) and saves it as a **timestamped PNG file**.  
It provides a quick way to create QR codes for links, text, or any custom data.

**NOTE:** This script is a simple utility — not a web application or interactive tool.

## Instructions

1. Run this command to install the required dependencies:

    ```bash
    pip install -r requirements.txt
    ```

2. The script will generate a PNG file in the current directory with a name like:

    ```
    qr_code_20251111110530.png
    ```

   The filename includes a timestamp to ensure uniqueness.

## Notes

- You can modify the `data` variable inside the script to encode any URL or text you want.
- The generated image can be opened by any image viewer or scanned using a mobile device.

## Resources

- qrcode Python Library Documentation: [https://pypi.org/project/qrcode/](https://pypi.org/project/qrcode/)
- Python `time` Module Documentation: [https://docs.python.org/3/library/time.html](https://docs.python.org/3/library/time.html)


