import pyttsx3
from pypdf import PdfReader
from tkinter import filedialog, Tk
from gtts import gTTS

# Hide Tkinter root window
root = Tk()
root.withdraw()

# Open file dialog
location = filedialog.askopenfilename(
    title="Select a PDF file",
    filetypes=[("PDF files", "*.pdf")]
)

full_text = ""

try:
    reader = PdfReader(location)
    total_pages = len(reader.pages)

    print("\nLocation of File  -------> " + location)
    print("\nTotal Number of Pages -------> " + str(total_pages))

    for page in reader.pages:
        content = page.extract_text()
        if content:
            full_text += content + "\n"

    if not full_text.strip():
        print(" No extractable text found. Maybe scanned PDF (use OCR).")
        exit()

    # Detect Language based on Unicode ranges
    if any('\u0C00' <= ch <= '\u0C7F' for ch in full_text):
        print("\nTelugu text detected → using Google TTS...")
        tts = gTTS(text=full_text, lang='te')
        tts.save("output_telugu.mp3")
        print(" Conversion Successful! Saved as output_telugu.mp3")

    elif any('\u0900' <= ch <= '\u097F' for ch in full_text):
        print("\n Hindi text detected → using Google TTS...")
        tts = gTTS(text=full_text, lang='hi')
        tts.save("output_hindi.mp3")
        print(" Conversion Successful! Saved as output_hindi.mp3")

    else:
        print("\n English/Other text detected → using pyttsx3...")
        audio = pyttsx3.init()
        print('Recommended Speed ------> 115')
        set_speed = input('Please Enter Your Preferred Reading Speed --------> ')
        audio.setProperty('rate', int(set_speed))

        audio.save_to_file(full_text, "output_english.mp3")
        print("Converting... \n Please Wait....")
        audio.runAndWait()
        print(" Conversion Successful! Saved as output_english.mp3")

except Exception as e:
    print("\n---------> Cannot Read PDF <---------")
    print("---------> Invalid PDF format <--------")
    print(f"Details: {e}")
