from fpdf import FPDF
import os

def generate_health_report(user_data: dict, filepath: str):
    """Generates a PDF Health Report."""
    pdf = FPDF()
    pdf.add_page()
    
    # Title
    pdf.set_font("Arial", 'B', 16)
    pdf.set_text_color(46, 139, 87) # Sea Green
    pdf.cell(200, 10, txt="NutriScan AI - Health & Nutrition Report", ln=True, align='C')
    
    pdf.ln(10)
    
    # User Info
    pdf.set_font("Arial", 'B', 12)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(200, 10, txt="User Profile", ln=True)
    pdf.set_font("Arial", size=10)
    pdf.cell(200, 8, txt=f"Name: {user_data.get('name', 'N/A')}", ln=True)
    pdf.cell(200, 8, txt=f"Age: {user_data.get('age', 'N/A')} | BMI: {user_data.get('bmi', 'N/A')}", ln=True)
    
    pdf.ln(5)
    
    # Recent Scans
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(200, 10, txt="Recent Food Scans Analysis", ln=True)
    pdf.set_font("Arial", size=10)
    
    for scan in user_data.get("recent_scans", []):
        pdf.cell(200, 8, txt=f"Product: {scan['product_name']} | NutriScore: {scan['nutriscore']}", ln=True)
        pdf.multi_cell(0, 8, txt=f"Analysis: {scan['analysis']}")
        pdf.ln(2)
        
    pdf.ln(5)
    
    # Predictions
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(200, 10, txt="AI Health Risk Predictions", ln=True)
    pdf.set_font("Arial", size=10)
    for pred in user_data.get("predictions", []):
        pdf.cell(200, 8, txt=f"{pred['disease']}: {pred['risk']} Risk", ln=True)

    # Output
    pdf.output(filepath)
    return filepath
