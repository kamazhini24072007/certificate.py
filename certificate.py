from reportlab.pdfgen import canvas
import os

def generate_pdf_cert(device_name, wipe_date, standard_used):
    
    # Downloads folder path
    downloads_path = os.path.join(os.path.expanduser("~"), "Downloads")
    
    file_path = os.path.join(downloads_path, "device_wipe_certificate.pdf")

    # Create PDF
    pdf = canvas.Canvas(file_path)

    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(150, 750, "Device Wipe Certificate")

    pdf.setFont("Helvetica", 12)
    pdf.drawString(100, 700, f"Device Name: {device_name}")
    pdf.drawString(100, 670, f"Wipe Date: {wipe_date}")
    pdf.drawString(100, 640, f"Standard Used: {standard_used}")

    pdf.drawString(100, 600, "This certifies that the device was securely wiped.")

    pdf.save()

    print("PDF certificate created at:", file_path)


# Example test
generate_pdf_cert("Laptop-01", "2026-03-16", "NIST 800-88")