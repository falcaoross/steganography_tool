🕵️‍♂️ Steganography Tool – Hide and Execute Batch Files Inside Images

This project is a Python-based steganography tool that hides (encodes) a .bat file inside an image and later extracts and executes it. It uses Least Significant Bit (LSB) encoding to embed file data within the image pixels, making the hidden content invisible to the naked eye.

🚀 Features

🔒 File Encryption via Steganography: Hides any text-based file (like .bat, .txt, .cmd) inside an image.

🖼️ Lossless Encoding: Uses the least significant bit (LSB) method to avoid visible distortion in the image.

🧩 Automatic Extraction & Execution: Decodes the hidden file from the image and executes it in a new command prompt.

💻 Matrix Effect Demo: Includes a sample batch script that produces a green "Matrix"-style rain animation in the terminal.

🧠 How It Works
1. Encoding

The script reads the .bat file and converts each character into binary.

Each bit is then stored in the RGB pixel values of the cover image using the LSB method.

The image is saved as a new .png file that visually looks identical but contains the hidden data.

2. Decoding

The script extracts the binary data from the image pixels.

The binary sequence is converted back to text until a special end delimiter (11111110) is detected.

The extracted content is written back into a .bat file and executed automatically in a new terminal window.

🧩 Project Structure
steganography-tool/
│
├── encode.py               # Script to encode file into image
├── decode.py               # Script to decode and execute file
├── matrix.bat              # Example batch file (Matrix effect)
├── cover.jpg               # Original cover image
├── encoded.png             # Output image with hidden data
└── README.md               # Documentation

⚙️ Installation & Setup
Prerequisites

Python 3.x

Pillow library (PIL)

Install Dependencies
pip install pillow

🧪 Usage
🔹 Encode a .bat file into an image
python encode.py


Example (inside encode.py):

encode_file_in_image("cover.jpg", "matrix.bat", "encoded.png")


Output:

[+] File encoded and saved to encoded.png

🔹 Decode and Run the Hidden Batch File
python decode.py


Output:

[+] Decoded Batch Script Content:
----------------------------------------
@echo off
color 0a
:loop
echo %random%%random%%random%
goto loop
----------------------------------------
[*] Running Matrix Effect in a new terminal...

🧱 Example: matrix.bat

This is a simple batch file that displays random numbers in green — resembling the Matrix rain effect.

@echo off
color 0a
:loop
echo %random%%random%%random%%random%%random%%random%
goto loop

⚠️ Notes & Limitations

The image must have enough pixels to store the hidden data.
If the .bat file is too large, you’ll get:

ValueError: File too large to encode in this image.


Currently supports text-based files only (e.g., .bat, .txt, .cmd).

Running encoded scripts automatically may trigger antivirus warnings. Use responsibly.
