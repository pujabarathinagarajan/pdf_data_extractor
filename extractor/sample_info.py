from pdf2image import convert_from_path
import pytesseract

def extract_sample_info(pdf_path):
    pages = convert_from_path(pdf_path)
    amount_due = None
    due_date = None
    total_gas_charge = None

    for i, page_image in enumerate(pages):
        text = pytesseract.image_to_string(page_image)
        # print(f"\n--- OCR Text from Page {i+1} ---")
        # print(text)

        lines = text.split("\n")
        for line in lines:
            if "Total Amount Due" in line and "by" in line:
                #print("Matched line:", line)
                words = line.split()
                if "by" in words:
                    by_index = words.index("by")
                    if len(words) > by_index + 2:
                        due_date = words[by_index + 1]
                        amount_due = words[by_index + 2]
                        break
            if "Total Gas Charges" in line:
                #print("Matched line:", line)
                words = line.split()
                total_gas_charge = words[len(words) - 1]
                break
        if due_date and amount_due and total_gas_charge:
            break

    return {
        "due_date": due_date,
        "amount_due": amount_due,
        "total_gas_charge": total_gas_charge
    }
