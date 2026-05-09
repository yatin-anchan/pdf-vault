import os
from pypdf import PdfReader, PdfWriter


def decrypt_pdfs(files, output_dir, password):
    for pdf_file in files:
        reader = PdfReader(pdf_file)

        if reader.is_encrypted:
            result = reader.decrypt(password)
            if result == 0:
                raise Exception(
                f"Wrong password for: {os.path.basename(file)}"
            )

        writer = PdfWriter()

        # copy pages
        for page in reader.pages:
            writer.add_page(page)

        # output path
        output_path = os.path.join(
            output_dir,
            f"decrypted_{os.path.basename(pdf_file)}"
        )

        # save
        with open(output_path, "wb") as f:
            writer.write(f)