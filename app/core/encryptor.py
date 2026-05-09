import os
from pypdf import PdfReader, PdfWriter


def encrypt_pdfs(files, output_dir, password):

    for pdf_file in files:

        reader = PdfReader(pdf_file)

        writer = PdfWriter()

        # copy pages
        for page in reader.pages:
            writer.add_page(page)

        # encrypt
        writer.encrypt(password)

        # output path
        output_path = os.path.join(
            output_dir,
            f"encrypted_{os.path.basename(pdf_file)}"
        )

        # save
        with open(output_path, "wb") as f:
            writer.write(f)