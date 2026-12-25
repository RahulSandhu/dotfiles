import io

import fitz
from PIL import Image
from PyPDF2 import PdfReader
from pytesseract import image_to_string


class PDFExtractor:
    def is_scanned_pdf(self, pdf_path: str) -> bool:
        reader = PdfReader(pdf_path)
        return all(not page.extract_text().strip() for page in reader.pages)

    def extract_text_from_scanned(self, pdf_path: str, pages: list[int]) -> str:
        doc = fitz.open(pdf_path)
        extracted_text = []

        for page_num in pages:
            page = doc.load_page(page_num)
            pix = page.get_pixmap()
            img = Image.open(io.BytesIO(pix.tobytes()))
            text = image_to_string(img, lang="chi_sim+eng")
            extracted_text.append(f"Page {page_num + 1}:\n{text}")

        return "\n\n".join(extracted_text)

    def extract_text_from_normal(self, pdf_path: str, pages: list[int]) -> str:
        reader = PdfReader(pdf_path)
        extracted_text = []

        for page_num in pages:
            page = reader.pages[page_num]
            extracted_text.append(f"Page {page_num + 1}:\n{page.extract_text()}")

        return "\n\n".join(extracted_text)

    def parse_pages(self, pages_str: str | None, total_pages: int) -> list[int]:
        if not pages_str:
            return list(range(total_pages))

        pages = []
        for part in pages_str.split(","):
            if not part.strip():
                continue
            try:
                page_num = int(part.strip())
                if page_num < 0:
                    page_num = total_pages + page_num
                elif page_num > 0:
                    page_num = page_num - 1
                else:
                    raise ValueError("PDF page number cannot be 0")
                if 0 <= page_num < total_pages:
                    pages.append(page_num)
            except ValueError:
                continue
        return sorted(set(pages))

    def extract_content(self, pdf_path: str, pages: str | None) -> str:
        if not pdf_path:
            raise ValueError("PDF path cannot be empty")

        try:
            is_scanned = self.is_scanned_pdf(pdf_path)
            reader = PdfReader(pdf_path)
            total_pages = len(reader.pages)
            selected_pages = self.parse_pages(pages, total_pages)

            if is_scanned:
                return self.extract_text_from_scanned(pdf_path, selected_pages)
            return self.extract_text_from_normal(pdf_path, selected_pages)
        except Exception as e:
            raise ValueError(f"Failed to extract PDF contents: {e}") from e
