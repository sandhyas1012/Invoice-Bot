import streamlit as st
import pandas as pd

def render_status_badge(status):
    """Renders a colorful status badge based on invoice status."""
    status = str(status).lower()
    status_class = "status-pending"
    if "paid" in status: status_class = "status-paid"
    elif "final" in status: status_class = "status-final"
    elif "draft" in status: status_class = "status-draft"
    elif "unpaid" in status: status_class = "status-unpaid"
    
    st.markdown(f'<span class="status-badge {status_class}">{status.upper()}</span>', unsafe_allow_html=True)

def render_key_value(label, value):
    """Renders a standardized key-value pair."""
    st.markdown(f"""
        <div>
            <div class="data-label">{label}</div>
            <div class="data-value">{value}</div>
        </div>
    """, unsafe_allow_html=True)

def render_line_items(items):
    """Renders line items as a dataframe."""
    st.markdown("### Line Items")
    if items and isinstance(items, list):
        df = pd.DataFrame(items)
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No line items found.")

def render_section_header(title):
    """Renders a section header with custom styling."""
    st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)
