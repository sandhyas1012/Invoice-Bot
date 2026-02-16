# Enterprise Invoice Parser

A production-grade Streamlit application for extracting structured data from invoices using Google Gemini 2.0 Flash.

## Features
- **Enterprise Schema**: Extracts metadata, vendor/customer details, line items, and financials.
- **Cost-Optimized**: Uses `gemini-2.0-flash-001` with robust token management.
- **Resilient**: Handles truncated JSON and common formatting errors.
- **Modular Architecture**: Clean separation of concerns (UI, Services, Utils).

## Setup

1.  **Clone/Download** the repository.
2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Configure Environment**:
    Create a `.env` file with your API key:
    ```ini
    OPENROUTER_API_KEY=your_key_here
    ```

## Usage

Run the application:
```bash
streamlit run app.py
```

## Structure
- `app.py`: Entry point.
- `src/config.py`: Configuration settings.
- `src/services/`: LLM integration.
- `src/ui/`: Reusable UI components.
- `src/utils/`: Helper functions.
