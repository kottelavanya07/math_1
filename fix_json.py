import re
import json

# Read the malformed JSON file
with open('static/formulae.json', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace unquoted keys with quoted keys
# Match patterns like: key: value and replace with "key": value
content = re.sub(r'(\{|,)\s*([a-zA-Z_][a-zA-Z0-9_]*)\s*:', r'\1 "\2":', content)

# Try to parse and validate
try:
    data = json.loads(content)
    # Write the corrected JSON
    with open('static/formulae.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("✓ JSON fixed successfully!")
except Exception as e:
    print(f"✗ Error: {e}")
    print("Manual fixing required")
