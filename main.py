from extractor.customer_info import extract_customer_info
import json
import os

DATA_DIR = "data"
OUTPUT_PATH = "output/customer_info.json"

def main():
    results = []

    for filename in os.listdir(DATA_DIR):
        if filename.lower().endswith(".pdf"):
            pdf_path = os.path.join(DATA_DIR, filename)
            extracted = extract_customer_info(pdf_path)

            for name, address in extracted:
                results.append({
                    "file": filename,
                    "name": name,
                    "address": address
                })

    # Print and save results
    print("Customer Info Found:")
    for entry in results:
        print(f"File: {entry['file']}")
        print(f"Name: {entry['name']}")
        print(f"Address: {entry['address']}")
        print("-" * 30)

    os.makedirs("output", exist_ok=True)
    with open(OUTPUT_PATH, "w") as f:
        json.dump(results, f, indent=2)

    print(f"\nSaved all extracted info to {OUTPUT_PATH}")

if __name__ == "__main__":
    main()
