import os
from dotenv import load_dotenv

load_dotenv()

# --- API CONFIGURATION ---
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
MODEL_ID = "google/gemini-2.0-flash-001" # Cost-effective & Fast
MAX_TOKENS = 4000
TEMPERATURE = 0.1

# --- SYSTEM PROMPT ---
SYSTEM_PROMPT = """You are an expert Autonomous Invoice Processing Agent.
Your task is to extract "Enterprise-Grade" data from the provided invoice image.

Return a SINGLE nested JSON object with the following structure.
If a field is missing, strictly return "N/A" (do NOT return null).

JSON Structure:
{
  "invoice_metadata": {
    "invoice_number": "String",
    "invoice_date": "YYYY-MM-DD",
    "due_date": "YYYY-MM-DD",
    "contract_number": "String",
    "status": "Look for timestamps/watermarks (Draft, Final, Paid, Pending)",
    "place_of_supply": "String",
    "currency": "String (ISO Code)"
  },
  "vendor_details": {
    "vendor_name": "String",
    "vendor_id": "String",
    "address": "String",
    "contact_person": "String",
    "email": "String",
    "phone": "String",
    "gstin_tax_id": "String"
  },
  "customer_details": {
    "customer_name": "String",
    "customer_id": "String",
    "address": "String",
    "contact_person": "String",
    "gstin_tax_id": "String"
  },
  "line_items": [
    {
      "item_name": "String",
      "hsn_sac_code": "String",
      "quantity": "Number",
      "rate": "Number",
      "tax_rate": "String (e.g. 18%)",
      "tax_amount": "Number",
      "total_amount": "Number"
    }
  ],
  "financials": {
    "sub_total": "Number",
    "total_tax_amount": "Number",
    "grand_total": "Number",
    "amount_in_words": "String"
  },
  "bank_details": {
    "bank_name": "String",
    "account_number": "String",
    "swift_ifsc_code": "String",
    "beneficiary_name": "String"
  }
}

Return ONLY valid JSON. 
Return ONLY valid JSON.
Do NOT include markdown formatting."""

# --- UI STYLES ---
CSS_STYLES = """
<style>
    .stApp {
        background-color: #0E1117;
        color: #FAFAFA;
    }
    .status-badge {
        padding: 5px 10px;
        border-radius: 15px;
        font-weight: bold;
        font-size: 14px;
        display: inline-block;
    }
    .status-paid, .status-final {
        background-color: #28a745;
        color: white;
    }
    .status-pending, .status-unpaid {
        background-color: #ffc107;
        color: black;
    }
    .status-draft {
        background-color: #6c757d;
        color: white;
    }
    .section-box {
        background-color: #1E1E1E;
        border: 1px solid #333333;
        border-radius: 8px;
        padding: 20px;
        margin-bottom: 20px;
    }
    .section-title {
        color: #A3A8B8;
        font-size: 14px;
        text-transform: uppercase;
        margin-bottom: 10px;
        font-weight: bold;
    }
    .data-label {
        color: #888;
        font-size: 12px;
    }
    .data-value {
        color: #fff;
        font-size: 16px;
        margin-bottom: 8px;
    }
    .uploaded-file-container {
        border: 2px dashed #464B5C;
        border-radius: 10px;
        padding: 30px;
        text-align: center;
    }
</style>
"""
