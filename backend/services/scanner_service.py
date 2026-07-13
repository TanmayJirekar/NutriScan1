import os
import io
try:
    import easyocr
except ImportError:
    easyocr = None
from PIL import Image
import cv2
import numpy as np
from pyzbar.pyzbar import decode

# Initialize EasyOCR reader (loads model into memory)
# We will use English
reader = None
def get_reader():
    global reader
    if reader is None and easyocr is not None:
        try:
            reader = easyocr.Reader(['en'], gpu=False)
        except Exception as e:
            print(f"Failed to initialize EasyOCR: {e}")
    return reader

def extract_text_from_image(image_bytes: bytes) -> str:
    """Extracts text from an image using EasyOCR."""
    ocr_reader = get_reader()
    if not ocr_reader:
        return "OCR module not available. Mock Text: Calories 200, Sugar 15g, Sodium 120mg."
    
    try:
        # Convert bytes to numpy array for OpenCV
        nparr = np.frombuffer(image_bytes, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        # Read text
        results = ocr_reader.readtext(img)
        
        # Extract and join text
        extracted_text = " ".join([res[1] for res in results])
        return extracted_text
    except Exception as e:
        print(f"OCR Error: {e}")
        return ""

def scan_barcode(image_bytes: bytes) -> dict:
    """Decodes a barcode from an image."""
    try:
        image = Image.open(io.BytesIO(image_bytes))
        decoded_objects = decode(image)
        
        if not decoded_objects:
            return {"status": "error", "message": "No barcode found"}
            
        barcode_data = decoded_objects[0].data.decode("utf-8")
        barcode_type = decoded_objects[0].type
        
        return {
            "status": "success",
            "barcode": barcode_data,
            "type": barcode_type,
            "mock_product_info": {
                "product_name": "Mock Product Data",
                "manufacturer": "Mock Manufacturer",
                "nutrition": "Calories: 150, Sugar: 10g"
            }
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}
