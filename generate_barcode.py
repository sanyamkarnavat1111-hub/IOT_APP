# generate_barcodes.py
from barcode import Code128, Code39, EAN13
from barcode.writer import ImageWriter

def generate_barcode(data: str, filename: str, barcode_type: str = "code128"):
    """
    Generate and save a barcode image.
    Args:
        data (str): The text or number to encode (digits only for EAN13).
        filename (str): Output image filename (without extension).
        barcode_type (str): 'code128', 'code39', or 'ean13'.
    """
    barcode_type = barcode_type.lower()
    writer = ImageWriter()
    if barcode_type == "code128":
        cls = Code128
    elif barcode_type == "code39":
        cls = Code39
    elif barcode_type == "ean13":
        cls = EAN13
    else:
        raise ValueError("Unsupported barcode type. Use code128, code39, or ean13.")

    try:
        code = cls(data, writer=writer)
        full_path = code.save(filename)
        print(f"✅ Barcode generated successfully: {full_path}")
    except Exception as e:
        print(f"❌ Error generating barcode: {e}")


if __name__ == "__main__":
    # Example barcodes
    generate_barcode("123456", "barcode_match")       # will match one compartment