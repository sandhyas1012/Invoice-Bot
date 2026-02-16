import streamlit as st
import base64
from src.config import CSS_STYLES
from src.services.llm_engine import extract_invoice_data
from src.services.sheets_engine import save_to_google_sheets
from src.ui.components import render_key_value, render_status_badge, render_line_items, render_section_header
from src.utils.helpers import encode_image

# Configure Streamlit page
st.set_page_config(layout="wide", page_title="Invoice Parser Pro", initial_sidebar_state="collapsed")

# Apply Global CSS
st.markdown(CSS_STYLES, unsafe_allow_html=True)

def main():
    st.title("🏢 Enterprise Invoice Parser")

    col1, col2 = st.columns([1, 1])

    # --- LEFT COLUMN: UPLOAD ---
    with col1:
        st.subheader("Document Upload")
        uploaded_file = st.file_uploader("Upload Invoice (PNG, JPG, PDF)", type=["png", "jpg", "jpeg", "pdf"])
        
        base64_image = None
        mime_type = None

        if uploaded_file is not None:
            file_type = uploaded_file.type
            if "image" in file_type:
                st.image(uploaded_file, caption="Preview", use_container_width=True)
                uploaded_file.seek(0)
                base64_image = encode_image(uploaded_file)
                mime_type = file_type
            elif "pdf" in file_type:
                try:
                    import fitz # pymupdf
                    doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
                    page = doc.load_page(0)
                    pix = page.get_pixmap()
                    img_data = pix.tobytes("png")
                    st.image(img_data, caption="Page 1 Preview", use_container_width=True)
                    base64_image = base64.b64encode(img_data).decode('utf-8')
                    mime_type = "image/png"
                except Exception as e:
                    st.error(f"PDF Error: {e}")
                    return

    # --- RIGHT COLUMN: RESULTS ---
    with col2:
        st.subheader("Extracted Data")
        
        # Sidebar Config
        with st.sidebar:
            st.header("⚙️ Configuration")
            sheet_name_input = st.text_input("Google Sheet Name", value="invoice")
            st.info(f"Target Sheet: **{sheet_name_input}**")
        
        if base64_image:
            with st.spinner("Processing with Gemini 2.0 Flash..."):
                data = extract_invoice_data(base64_image, mime_type)
            
            if "error" in data:
                st.error(f"Error: {data['error']}")
                with st.expander("Debug"):
                    st.text(data.get("raw_content", ""))
            else:
                # --- TOP BAR ---
                meta = data.get("invoice_metadata", {})
                
                # Display Top Bar
                c1, c2, c3 = st.columns([2, 1, 1])
                with c1:
                    st.markdown(f"## Invoice #{meta.get('invoice_number', 'N/A')}")
                with c2:
                    st.caption("Date")
                    st.write(meta.get("invoice_date", "N/A"))
                with c3:
                    render_status_badge(meta.get("status", "Pending"))
                
                st.divider()

                # --- PARTIES SECTION ---
                p_col1, p_col2 = st.columns(2)
                
                with p_col1:
                    st.markdown('<div class="section-box">', unsafe_allow_html=True)
                    render_section_header("Vendor Details")
                    v = data.get("vendor_details", {})
                    render_key_value("Name", v.get("vendor_name", "N/A"))
                    render_key_value("Address", v.get("address", "N/A"))
                    render_key_value("Email", v.get("email", "N/A"))
                    st.markdown('</div>', unsafe_allow_html=True)

                with p_col2:
                    st.markdown('<div class="section-box">', unsafe_allow_html=True)
                    render_section_header("Customer Details")
                    c = data.get("customer_details", {})
                    render_key_value("Name", c.get("customer_name", "N/A"))
                    render_key_value("ID", c.get("customer_id", "N/A"))
                    render_key_value("Address", c.get("address", "N/A"))
                    st.markdown('</div>', unsafe_allow_html=True)

                # --- LINE ITEMS ---
                render_line_items(data.get("line_items", []))

                # --- FINANCIALS ---
                st.divider()
                f = data.get("financials", {})
                f_col1, f_col2 = st.columns([3, 1])
                with f_col2:
                    render_key_value("Sub Total", f.get("sub_total", "N/A"))
                    render_key_value("Tax", f.get("total_tax_amount", "N/A"))
                    st.markdown(f"### Total: {f.get('grand_total', 'N/A')}")

                # --- SAVE BUTTON ---
                st.divider()
                if st.button("💾 Save to Google Sheets", type="primary"):
                    with st.spinner(f"Saving to '{sheet_name_input}'..."):
                        result = save_to_google_sheets(data, sheet_name=sheet_name_input)
                        if "success" in result:
                            st.success(f"✅ Invoice saved! ({result['rows']} rows added)")
                            st.balloons()
                        else:
                            st.error(f"Save Failed: {result.get('error')}")

                # --- FOOTER ---
                with st.expander("Bank Details"):
                    st.json(data.get("bank_details", {}))
                
                with st.expander("View Raw JSON"):
                    st.json(data)

if __name__ == "__main__":
    main()
