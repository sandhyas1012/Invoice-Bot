from fpdf import FPDF

class SachaInvoice(FPDF):
    def header(self):
        # --- TOP BANNER (Status & ID) ---
        self.set_font('Arial', 'B', 12)
        self.set_text_color(100, 100, 100) # Grey
        self.cell(0, 8, 'TAX INVOICE', 0, 0, 'L')
        self.set_text_color(200, 50, 50) # Red for Status
        self.cell(0, 8, 'STATUS: PENDING / UNPAID', 0, 1, 'R')
        self.ln(5)

        # --- LOGO / VENDOR SECTION (Left) ---
        self.set_text_color(0, 0, 0)
        self.set_font('Arial', 'B', 20)
        # CHANGED: Company Name
        self.cell(95, 10, 'Sacha Globals', 0, 1, 'L')
        
        self.set_font('Arial', '', 9)
        self.cell(95, 5, '123 Business Park, Tech District', 0, 1)
        self.cell(95, 5, 'Silicon Valley, CA 94000, USA', 0, 1)
        # CHANGED: Email to match company
        self.cell(95, 5, 'Email: accounts@sachaglobals.com', 0, 1)
        self.cell(95, 5, 'Phone: +1-555-0199-888', 0, 1)
        
        # Vendor Specifics
        self.ln(2)
        self.set_font('Arial', 'B', 9)
        self.cell(30, 5, 'Vendor ID:', 0, 0); self.set_font('Arial', '', 9); self.cell(65, 5, 'SG-887766', 0, 1)
        self.set_font('Arial', 'B', 9)
        self.cell(30, 5, 'GSTIN / Tax ID:', 0, 0); self.set_font('Arial', '', 9); self.cell(65, 5, '99SGX1234F1Z5', 0, 1)
        
        # --- INVOICE METADATA (Top Right Box) ---
        self.set_xy(110, 20)
        
        # Draw a box for the Invoice Details
        self.set_fill_color(245, 245, 245)
        self.rect(110, 18, 90, 45, 'F')
        
        self.set_xy(115, 22)
        self.set_font('Arial', 'B', 10)
        self.cell(40, 6, 'Invoice Number:', 0, 0); self.cell(40, 6, 'INV-2026-SG01', 0, 1, 'R')
        
        self.set_x(115)
        self.cell(40, 6, 'Invoice Date:', 0, 0); self.cell(40, 6, 'Feb 15, 2026', 0, 1, 'R')
        
        self.set_x(115)
        self.cell(40, 6, 'Due Date:', 0, 0); self.cell(40, 6, 'Mar 15, 2026', 0, 1, 'R')
        
        self.set_x(115)
        self.cell(40, 6, 'PO / Contract #:', 0, 0); self.cell(40, 6, 'CTR-SACHA-09', 0, 1, 'R')
        
        self.set_x(115)
        self.cell(40, 6, 'Place of Supply:', 0, 0); self.cell(40, 6, 'California (06)', 0, 1, 'R')

        self.ln(20)

    def footer(self):
        self.set_y(-30)
        self.set_font('Arial', 'B', 9)
        self.cell(0, 5, 'BANKING DETAILS FOR PAYMENT:', 0, 1, 'L')
        self.set_font('Arial', '', 8)
        self.cell(0, 5, 'Bank Name: Global Trust Bank', 0, 1, 'L')
        self.cell(0, 5, 'Account No: 987-654-3210 | SWIFT: GTBUS33', 0, 1, 'L')
        # CHANGED: Beneficiary Name
        self.cell(0, 5, 'Beneficiary: Sacha Globals LLC', 0, 1, 'L')
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, 'Page %s' % self.page_no(), 0, 0, 'C')

def generate_invoice():
    pdf = SachaInvoice()
    pdf.add_page()

    # --- BILL TO SECTION ---
    pdf.set_y(70)
    pdf.set_fill_color(220, 220, 220)
    pdf.set_font('Arial', 'B', 10)
    pdf.cell(0, 8, '   BILL TO (CUSTOMER DETAILS)', 0, 1, 'L', True)
    
    pdf.ln(2)
    pdf.set_font('Arial', 'B', 10); pdf.cell(35, 5, 'Customer Name:', 0, 0)
    pdf.set_font('Arial', '', 10); pdf.cell(0, 5, 'Apex Innovations Pvt Ltd', 0, 1)
    
    pdf.set_font('Arial', 'B', 10); pdf.cell(35, 5, 'Customer ID:', 0, 0)
    pdf.set_font('Arial', '', 10); pdf.cell(0, 5, 'CUST-X0921', 0, 1)
    
    pdf.set_font('Arial', 'B', 10); pdf.cell(35, 5, 'Address:', 0, 0)
    pdf.set_font('Arial', '', 10); pdf.cell(0, 5, '123 Tech Park, Sector 5, Bangalore, India', 0, 1)
    
    pdf.set_font('Arial', 'B', 10); pdf.cell(35, 5, 'Contact:', 0, 0)
    pdf.set_font('Arial', '', 10); pdf.cell(0, 5, 'Mason Simpson (mason@apex.com)', 0, 1)
    
    pdf.set_font('Arial', 'B', 10); pdf.cell(35, 5, 'Customer GST:', 0, 0)
    pdf.set_font('Arial', '', 10); pdf.cell(0, 5, '29ABCDE1234F1Z5', 0, 1)
    
    pdf.ln(5)

    # --- TABLE HEADER ---
    pdf.set_fill_color(50, 50, 80) # Dark Blue
    pdf.set_text_color(255, 255, 255) # White Text
    pdf.set_font('Arial', 'B', 10)
    
    col_w = [15, 75, 20, 15, 25, 15, 25]
    headers = ['No.', 'Item Description', 'HSN', 'Qty', 'Rate', 'Tax%', 'Total']
    
    for i, h in enumerate(headers):
        pdf.cell(col_w[i], 8, h, 1, 0, 'C', True)
    pdf.ln()

    # --- TABLE ROWS ---
    pdf.set_text_color(0, 0, 0)
    pdf.set_font('Arial', '', 9)
    
    items = [
        ('1', 'AI Model Integration (Qwen-72B)', '998313', '10', '150.00', '18%', '1,500.00'),
        ('2', 'Streamlit Dashboard Dev', '998314', '25', '120.00', '18%', '3,000.00'),
        ('3', 'Cloud GPU Hosting (A100)', '997331', '1', '500.00', '18%', '500.00'),
        ('4', 'Legacy Data Migration', '998313', '8', '100.00', '18%', '800.00'),
    ]
    
    for row in items:
        for i, txt in enumerate(row):
            align = 'C' if i in [0, 2, 3, 5] else 'L'
            if i in [4, 6]: align = 'R'
            pdf.cell(col_w[i], 8, txt, 1, 0, align)
        pdf.ln()

    # --- TOTALS SECTION ---
    pdf.ln(5)
    
    pdf.set_xy(10, pdf.get_y())
    pdf.set_font('Arial', '', 8)
    pdf.multi_cell(100, 5, "Terms & Conditions:\n1. Payment due within 30 days.\n2. Late fees of 2% applicable after due date.\n3. Make checks payable to 'Sacha Globals'.")
    
    y_start = pdf.get_y() - 15
    pdf.set_xy(130, y_start)
    
    pdf.set_font('Arial', '', 10)
    pdf.cell(35, 6, 'Sub Total:', 0, 0, 'R')
    pdf.cell(35, 6, '$5,800.00', 1, 1, 'R')
    
    pdf.set_x(130)
    pdf.cell(35, 6, 'Tax (18% GST):', 0, 0, 'R')
    pdf.cell(35, 6, '$1,044.00', 1, 1, 'R')
    
    pdf.set_x(130)
    pdf.set_font('Arial', 'B', 11)
    pdf.set_fill_color(200, 255, 200)
    pdf.cell(35, 8, 'Grand Total:', 0, 0, 'R', True)
    pdf.cell(35, 8, '$6,844.00', 1, 1, 'R', True)

    pdf.output('Sacha_Globals_Invoice.pdf')
    print("PDF Generated: Sacha_Globals_Invoice.pdf")

if __name__ == '__main__':
    generate_invoice()