import os

directory = r"d:\project 2\Florist & Wedding Decoration Service"

css_fix = """  html.dark .text-on-tertiary-fixed-variant,
  html.dark .text-on-secondary-container,
  html.dark .text-on-surface-variant,
  html.dark .text-tertiary,
  html.dark .text-outline,
  html.dark p:not(.text-white):not(.text-[#0b2013]) {
    color: #b4cdb8 !important;
  }"""

for filename in os.listdir(directory):
    if filename.endswith(".html"):
        filepath = os.path.join(directory, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
            
        if "html.dark .text-on-surface-variant {" in content and "html.dark p:not(.text-white)" not in content:
            old_str = "html.dark .text-on-surface-variant {\n    color: #b4cdb8 !important;\n  }"
            if old_str in content:
                content = content.replace(old_str, css_fix)
            else:
                old_str_2 = "html.dark .text-on-surface-variant {\n    color: #b4cdb8 !important;\n  }"
                # regex replacement fallback
                import re
                content = re.sub(r'html\.dark \.text-on-surface-variant \{\s*color:\s*#b4cdb8 !important;\s*\}', css_fix, content)
                
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"Updated dark text contrast rule in {filename}")

print("Dark text fix script completed.")
