import os
import re

new_svg = '''<svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" style="margin-right: 8px; vertical-align: text-bottom;">
  <rect x="2" y="2" width="2" height="20" rx="1" fill="var(--brand-orange)"/>
  <path d="M4 2H9V7H4V2Z" fill="var(--brand-orange)"/>
  <path d="M14 2H19V7H14V2Z" fill="var(--brand-orange)"/>
  <path d="M9 7H14V12H9V7Z" fill="var(--brand-orange)"/>
  <path d="M19 7H24V12H19V7Z" fill="var(--brand-orange)"/>
  <path d="M4 12H9V17H4V12Z" fill="var(--brand-orange)"/>
  <path d="M14 12H19V17H14V12Z" fill="var(--brand-orange)"/>
</svg>'''

directory = r"d:\June Websites\Motorsport & Racing Team Website"

# Regex to find <svg...> and everything until </svg> right before RACING TEAM
pattern = re.compile(r'<svg[^>]*>.*?</svg>(?=\s*RACING TEAM)', re.DOTALL | re.IGNORECASE)

for filename in os.listdir(directory):
    if filename.endswith(".html"):
        filepath = os.path.join(directory, filename)
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        new_content = pattern.sub(new_svg, content)
        
        if new_content != content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Updated {filename}")

# Now write the favicon.svg
favicon_path = os.path.join(directory, "assets", "images", "favicon.svg")
favicon_svg = '''<svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="2" y="2" width="2" height="20" rx="1" fill="#FF5722"/>
  <path d="M4 2H9V7H4V2Z" fill="#FF5722"/>
  <path d="M14 2H19V7H14V2Z" fill="#FF5722"/>
  <path d="M9 7H14V12H9V7Z" fill="#FF5722"/>
  <path d="M19 7H24V12H19V7Z" fill="#FF5722"/>
  <path d="M4 12H9V17H4V12Z" fill="#FF5722"/>
  <path d="M14 12H19V17H14V12Z" fill="#FF5722"/>
</svg>'''

os.makedirs(os.path.dirname(favicon_path), exist_ok=True)
with open(favicon_path, 'w', encoding='utf-8') as f:
    f.write(favicon_svg)
print("Updated favicon.svg")
