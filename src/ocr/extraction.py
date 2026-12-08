from pdf2image import convert_from_path
import pytesseract
import cv2
import numpy as np

def extract_text_from_pdf(pdf_path):
    images = convert_from_path(pdf_path, dpi=300)
    full_text = ""

    for img in images:
        img = np.array(img)

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        # 🔥 BEST preprocessing
        gray = cv2.bilateralFilter(gray, 9, 75, 75)
        _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)

        text = pytesseract.image_to_string(thresh, config='--oem 3 --psm 6')
        full_text += text + "\n"

    return full_text

if __name__ == "__main__":
    sample_pdf = "Medical Report/data/sample/doc1.pdf"
    text = extract_text_from_pdf(sample_pdf)

    # Ensure processed directory exists
    os.makedirs("Medical Report/data/processed", exist_ok=True)

    # Save extracted text
    output_path = "Medical Report/data/processed/report_text.txt"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"✅ Text extraction complete. Saved to {output_path}")