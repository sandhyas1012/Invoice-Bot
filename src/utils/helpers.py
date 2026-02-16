import base64
import json
import re
import ast

def encode_image(image_file):
    """Encodes a file object to base64 string."""
    return base64.b64encode(image_file.getvalue()).decode('utf-8')

def clean_and_parse_json(content):
    """
    Robustly extracts and parses JSON content from a string.
    Handles markdown code blocks, truncated JSON, and python-style dicts.
    """
    try:
        # 1. Remove markdown code blocks if present
        if "```" in content:
            match = re.search(r"```(?:json)?\s*(.*)\s*```", content, re.DOTALL)
            if match:
                content = match.group(1)
            else:
                content = content.replace("```json", "").replace("```", "")
        
        content = content.strip()
        
        # 2. Extract the JSON object part
        start_idx = content.find('{')
        end_idx = content.rfind('}')
        
        if start_idx != -1:
            if end_idx != -1:
                content = content[start_idx:end_idx+1]
            else:
                # Truncated case: Try to recover
                content = content[start_idx:]
                content = content.rstrip(', \n\t')
                open_count = content.count('{')
                close_count = content.count('}')
                missing = open_count - close_count
                if missing > 0:
                    content += '}' * missing
        
        # 3. Try standard JSON parsing
        try:
            return json.loads(content)
        except json.JSONDecodeError as e_json:
            # 4. Fallback Strategies
            # Fix trailing commas
            try:
                content_fixed = re.sub(r',\s*([\]}])', r'\1', content)
                return json.loads(content_fixed)
            except:
                pass
            
            # Try python literal eval (for single quotes or None/True/False)
            try:
                content_py = content.replace("null", "None").replace("true", "True").replace("false", "False")
                return ast.literal_eval(content_py)
            except Exception as e_ast:
                raise ValueError(f"Failed to parse. JSON Error: {e_json}. AST Error: {e_ast}. Raw snippet: {content[:200]}...")

    except Exception as e:
        return {"error": str(e), "raw_content": content}
