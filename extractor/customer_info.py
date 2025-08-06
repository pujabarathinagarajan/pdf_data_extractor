import fitz  # PyMuPDF

def extract_customer_info(pdf_path):
    doc = fitz.open(pdf_path)
    customer_info = []

    for page in doc:
        text = page.get_text()
        lines = text.split("\n")

        for i in range(len(lines) - 2):
            name_line = lines[i].strip()
            street_line = lines[i + 1].strip()
            city_state_zip_line = lines[i + 2].strip()

            if (
                name_line.isupper()
                and name_line.replace(" ", "").isalpha()
                and any(char.isdigit() for char in street_line)
                and "," in city_state_zip_line and any(char.isdigit() for char in city_state_zip_line)
            ):
                full_address = f"{street_line}, {city_state_zip_line}"
                customer_info.append((name_line, full_address))

    doc.close()

    # Remove duplicates
    unique_info = list(set(customer_info))
    return unique_info
