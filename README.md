# Image Compressor

A simple web app built with [Streamlit](https://streamlit.io/) that lets you upload an image and compress it to reduce its file size, with an adjustable quality slider and live before/after size comparison.

## Features

- Upload PNG/JPG/JPEG images
- Preview the original image and its file size
- Adjust JPEG compression quality with a slider (10–100)
- Compress and preview the result
- See the compressed file size and the percentage reduction
- Download the compressed image

## Demo

Run it locally and open the app in your browser — see [Usage](#usage) below.

## Requirements

- Python 3.9+
- pip

## Installation

1. Clone the repository

   ```bash
   git clone https://github.com/Arslan3324/image-compressor.git
   cd image-compressor
   ```

2. (Recommended) Create and activate a virtual environment

   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS / Linux
   source venv/bin/activate
   ```

3. Install the dependencies

   ```bash
   pip install -r requirements.txt
   ```

## Usage

Start the Streamlit app:

```bash
streamlit run app.py
```

This opens the app in your default browser (usually at `http://localhost:8501`). Then:

1. Click **Choose an image** and upload a PNG or JPG file.
2. Review the original image and its size.
3. Use the **Compression Quality** slider to choose a quality level (lower = smaller file, more compression artifacts).
4. Click **Compress Image** to generate the compressed version.
5. Review the compressed image, its new size, and the percentage reduction.
6. Click **Download Compressed Image** to save the result as a JPEG.

## How it works

The app converts the uploaded image to RGB (so images with transparency, like PNGs, can be saved as JPEG) and re-encodes it using [Pillow](https://python-pillow.org/)'s JPEG encoder at the quality level you choose. Lower quality values apply more compression, producing a smaller file at the cost of some image detail.

## Project structure

```
.
├── app.py             # Streamlit app
├── requirements.txt   # Python dependencies
└── README.md
```

## Tech stack

- [Streamlit](https://streamlit.io/) — web UI
- [Pillow](https://python-pillow.org/) — image processing / JPEG compression
- [rembg](https://github.com/danielgatis/rembg) — background removal (dependency available for future features)

## License

This project is available for personal and educational use.
