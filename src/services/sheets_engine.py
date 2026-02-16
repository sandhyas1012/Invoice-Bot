import gspread
from oauth2client.service_account import ServiceAccountCredentials
import pandas as pd
import streamlit as st
import datetime

def save_to_google_sheets(data, sheet_name="Invoice_DB", credentials_file="google_credentials.json"):
    """
    Saves extracted invoice data to a Google Sheet.
    Flattens the nested JSON into a single row.
    """
    # 1. Authenticate
    scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
    
    try:
        creds = ServiceAccountCredentials.from_json_keyfile_name(credentials_file, scope)
        client = gspread.authorize(creds)
    except FileNotFoundError:
        return {"error": f"Credentials file '{credentials_file}' not found. Please upload it to the root directory."}
    except Exception as e:
        return {"error": f"Authentication failed: {str(e)}"}

    # 2. Open Sheet
    try:
        sheet = client.open(sheet_name).sheet1
    except gspread.exceptions.APIError as e:
        if "Google Drive API has not been used" in str(e):
            return {"error": "Google Drive API is disabled. Please enable it in your Google Cloud Console for this project."}
        return {"error": f"Google API Error: {str(e)}"}
    except gspread.SpreadsheetNotFound:
        return {"error": f"Sheet '{sheet_name}' not found. Please create it and share it with the client email."}
    except Exception as e:
         return {"error": f"Sheet Error: {str(e)}"}

    # 3. Flatten Data
    meta = data.get("invoice_metadata", {})
    vendor = data.get("vendor_details", {})
    customer = data.get("customer_details", {})
    financials = data.get("financials", {})
    bank = data.get("bank_details", {})
    line_items = data.get("line_items", []) # List

    # Helper to clean N/A
    def v(val): return val if val is not None else ""

    # Prepare Row Data (One row per invoice? Or per line item? 
    # User asked for "Appends the Row: Adds this list as a new row".
    # Usually for DBs, it's better to have one row per invoice OR one row per line item.
    # Given the requested columns, the Line Items are at the end.
    # If there are multiple line items, we can either:
    # A) Join them into a string (e.g., "Item 1, Item 2")
    # B) Add multiple rows (one per item), duplicating the invoice info.
    # Let's assume (B) is cleaner for data analysis, but let's stick to the prompt implication.
    # User said: "Line Items (The Table Data)... Appends the Row".
    # If I append *a* row, I can't fit a list unless I json-stringify it or add multiple rows.
    # I will implement adding MULTIPLE rows (one for each line item) is best practice, 
    # BUT simplest is often just saving the main invoice info.
    # Let's read the prompt carefully: "Flatten the Data: ... Line Items ... Appends the Row".
    # It implies ONE row. So I will format Line Items as a string summary or JSON string.
    # UPDATE: Re-reading "6. Line Items... Appends the Row". It lists columns for Item Desc, Qty etc.
    # This strongly signifies ONE ROW PER LINE ITEM. I will do that as it's the only way to fill those columns properly.

    rows_to_add = []
    
    # Common Invoice Data
    invoice_data = [
        # Metadata
        v(meta.get("invoice_number")),
        v(meta.get("invoice_date")),
        v(meta.get("due_date")),
        v(meta.get("contract_number")),
        v(meta.get("status")),
        v(meta.get("place_of_supply")),
        v(meta.get("currency")),
        
        # Vendor
        v(vendor.get("vendor_name")),
        v(vendor.get("vendor_id")),
        v(vendor.get("address")),
        v(vendor.get("contact_person")),
        v(vendor.get("email")),
        v(vendor.get("phone")),
        v(vendor.get("gstin_tax_id")),

        # Customer
        v(customer.get("customer_name")),
        v(customer.get("customer_id")),
        v(customer.get("address")),
        v(customer.get("contact_person")),
        v(customer.get("gstin_tax_id")),

        # Financials
        v(financials.get("sub_total")),
        v(financials.get("total_tax_amount")),
        v(financials.get("grand_total")),
        v(financials.get("amount_in_words")),

        # Bank
        v(bank.get("bank_name")),
        v(bank.get("account_number")),
        v(bank.get("swift_ifsc_code")),
        v(bank.get("beneficiary_name")),
    ]

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    if not line_items:
        # Save at least the invoice even if no items
        row = [timestamp] + invoice_data + ["", "", "", "", "", ""] # Empty line item cols
        rows_to_add.append(row)
    else:
        # AGGREGATE Line Items into single cells with newlines
        # This ensures 1 Row per Invoice
        item_names = "\n".join([v(i.get("item_name")) for i in line_items])
        hsns = "\n".join([v(i.get("hsn_sac_code")) for i in line_items])
        qtys = "\n".join([str(v(i.get("quantity"))) for i in line_items])
        rates = "\n".join([str(v(i.get("rate"))) for i in line_items])
        taxes = "\n".join([v(i.get("tax_rate")) for i in line_items])
        totals = "\n".join([str(v(i.get("total_amount"))) for i in line_items])

        item_data = [item_names, hsns, qtys, rates, taxes, totals]
        
        # Single Row: Timestamp + Invoice Data + Aggregated Items
        row = [timestamp] + invoice_data + item_data
        rows_to_add.append(row)

    # 4. Check for Headers & Append
    try:
        # Check if header row exists
        header_row = sheet.row_values(1)
        if not header_row:
            # Define Headers
            headers = [
                "Timestamp",
                "Invoice Number", "Invoice Date", "Due Date", "Contract/PO", "Status", "Place of Supply", "Currency",
                "Vendor Name", "Vendor ID", "Vendor Address", "Vendor Contact", "Vendor Email", "Vendor Phone", "Vendor Tax ID",
                "Customer Name", "Customer ID", "Customer Address", "Customer Contact", "Customer Tax ID",
                "Sub Total", "Tax Amount", "Grand Total", "Amount in Words",
                "Bank Name", "Account Number", "SWIFT/IFSC", "Beneficiary",
                "Item Name", "HSN/SAC", "Quantity", "Rate", "Tax Rate", "Line Total"
            ]
            sheet.insert_row(headers, 1) # Force insert at top

        sheet.append_rows(rows_to_add)
        return {"success": True, "rows": len(rows_to_add)}
    except Exception as e:
        return {"error": f"Failed to append rows: {str(e)}"}
