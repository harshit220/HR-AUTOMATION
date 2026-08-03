import fitz
import pytesseract
from PIL import Image
import io

Image.MAX_IMAGE_PIXELS = None


def read_pdfs(pdf_files):

    all_text = ""

    for pdf in pdf_files:

        print(f"\nReading: {pdf}")

        document = fitz.open(pdf)

        print("Pages:", len(document))

        for page_no, page in enumerate(document):

            print(f"\nProcessing Page {page_no + 1}")

            # Smaller image
            pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))

            img_bytes = pix.tobytes("png")

            image = Image.open(io.BytesIO(img_bytes))

            text = pytesseract.image_to_string(
                image,
                config="--oem 3 --psm 6"
            )

            print("Characters:", len(text))
            print(text[:500])

            all_text += text + "\n"

        document.close()

    return all_text