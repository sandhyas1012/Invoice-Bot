from openai import OpenAI
import os
from ..config import OPENROUTER_BASE_URL, OPENROUTER_API_KEY, MODEL_ID, MAX_TOKENS, TEMPERATURE, SYSTEM_PROMPT
from ..utils.helpers import clean_and_parse_json

# Initialize OpenAI client
client = OpenAI(
    base_url=OPENROUTER_BASE_URL,
    api_key=OPENROUTER_API_KEY
)

def extract_invoice_data(base64_image, mime_type):
    """
    Sends the image to the Gemini model and returns the extracted JSON data.
    """
    try:
        response = client.chat.completions.create(
            model=MODEL_ID,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": SYSTEM_PROMPT},
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:{mime_type};base64,{base64_image}"
                            }
                        }
                    ]
                }
            ],
            temperature=TEMPERATURE,
            max_tokens=MAX_TOKENS
        )
        content = response.choices[0].message.content
        
        # Use helper utility to clean and parse
        data = clean_and_parse_json(content)
        
        # If the helper returns an error dict, pass it through
        if isinstance(data, dict) and "error" in data:
            return data
            
        return data

    except Exception as e:
        return {"error": str(e), "raw_content": content if 'content' in locals() else "No content"}
