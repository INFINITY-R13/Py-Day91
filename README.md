# Py-Day91: PDF to Speech Converter

A Python script that converts PDF files into speech audio.

## Features

- Extract text from PDF files
- Convert text to speech (play directly or save to file)
- Adjustable speech rate
- Support for multi-page PDFs
- Command-line interface

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Basic usage (play speech):
```bash
python pdf_to_speech.py document.pdf
```

### Adjust speech rate:
```bash
python pdf_to_speech.py document.pdf --rate 180
```

### Save to audio file:
```bash
python pdf_to_speech.py document.pdf --output audio.mp3
```

## Requirements

- Python 3.6+
- PyPDF2: For PDF text extraction
- pyttsx3: For text-to-speech conversion

## How It Works

1. The script reads the PDF file using PyPDF2
2. Extracts text from all pages
3. Uses pyttsx3 to convert the text to speech
4. Either plays the audio or saves it to a file
