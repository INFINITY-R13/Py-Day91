#!/usr/bin/env python3
"""
PDF to Speech Converter
Converts text from a PDF file into speech audio.
"""

import sys
import argparse
from pathlib import Path

try:
    import PyPDF2
    import pyttsx3
except ImportError as e:
    print(f"Error: Missing required library - {e}")
    print("\nPlease install required packages:")
    print("pip install PyPDF2 pyttsx3")
    sys.exit(1)


def extract_text_from_pdf(pdf_path):
    """Extract text content from a PDF file."""
    try:
        with open(pdf_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            text = ""
            
            print(f"Processing {len(pdf_reader.pages)} pages...")
            
            for page_num, page in enumerate(pdf_reader.pages, 1):
                page_text = page.extract_text()
                if page_text:
                    text += page_text + " "
                print(f"Extracted page {page_num}/{len(pdf_reader.pages)}")
            
            return text.strip()
    except FileNotFoundError:
        print(f"Error: File '{pdf_path}' not found.")
        sys.exit(1)
    except Exception as e:
        print(f"Error reading PDF: {e}")
        sys.exit(1)


def text_to_speech(text, rate=150, save_to_file=None):
    """Convert text to speech."""
    if not text:
        print("No text to convert to speech.")
        return
    
    engine = pyttsx3.init()
    engine.setProperty('rate', rate)
    
    if save_to_file:
        print(f"Saving speech to {save_to_file}...")
        engine.save_to_file(text, save_to_file)
        engine.runAndWait()
        print(f"Audio saved to {save_to_file}")
    else:
        print("Speaking...")
        engine.say(text)
        engine.runAndWait()
        print("Done!")


def main():
    parser = argparse.ArgumentParser(
        description="Convert PDF file to speech",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python pdf_to_speech.py document.pdf
  python pdf_to_speech.py document.pdf --rate 180
  python pdf_to_speech.py document.pdf --output audio.mp3
        """
    )
    
    parser.add_argument('pdf_file', help='Path to the PDF file')
    parser.add_argument('--rate', type=int, default=150, 
                        help='Speech rate (words per minute, default: 150)')
    parser.add_argument('--output', '-o', help='Save audio to file instead of playing')
    
    args = parser.parse_args()
    
    # Validate PDF file
    pdf_path = Path(args.pdf_file)
    if not pdf_path.exists():
        print(f"Error: File '{args.pdf_file}' does not exist.")
        sys.exit(1)
    
    if pdf_path.suffix.lower() != '.pdf':
        print(f"Warning: '{args.pdf_file}' may not be a PDF file.")
    
    # Extract text from PDF
    print(f"Reading PDF: {args.pdf_file}")
    text = extract_text_from_pdf(args.pdf_file)
    
    if not text:
        print("No text found in PDF.")
        sys.exit(1)
    
    print(f"\nExtracted {len(text)} characters")
    
    # Convert to speech
    text_to_speech(text, rate=args.rate, save_to_file=args.output)


if __name__ == "__main__":
    main()
