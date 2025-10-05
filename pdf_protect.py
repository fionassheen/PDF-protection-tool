import PyPDF2
import sys
import os

def encrypt_pdf(input_file, output_file, password):
    try:
        # Check if input file exists
        if not os.path.exists(input_file):
            print(f"[!] Error: Input file '{input_file}' does not exist.")
            return

        # Check if output file already exists
        if os.path.exists(output_file):
            choice = input(f"[?] '{output_file}' already exists. Overwrite? (y/n): ").lower()
            if choice != 'y':
                print("[*] Operation cancelled by user.")
                return

        # Open the existing PDF
        with open(input_file, "rb") as pdf_file:
            reader = PyPDF2.PdfReader(pdf_file)
            writer = PyPDF2.PdfWriter()

            # Copy all pages to writer
            for page in reader.pages:
                writer.add_page(page)

            # Encrypt with password
            writer.encrypt(password)

            # Write output
            with open(output_file, "wb") as out_file:
                writer.write(out_file)

        print(f"[+] PDF successfully encrypted as '{output_file}'")

    except Exception as e:
        print(f"[!] Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python pdf_protect.py input.pdf output.pdf password")
    else:
        input_pdf = sys.argv[1]
        output_pdf = sys.argv[2]
        password = sys.argv[3]
        encrypt_pdf(input_pdf, output_pdf, password)