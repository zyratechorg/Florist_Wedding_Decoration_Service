import os
import re

directory = r"d:\project 2\Florist & Wedding Decoration Service"

# High-resolution, curated Unsplash floral photography library (4K / HD quality)
high_res_images = [
    "https://images.unsplash.com/photo-1519741497674-611481863552?q=80&w=1600&auto=format&fit=crop",
    "https://images.unsplash.com/photo-1526047932273-341f2a7631f9?q=80&w=1600&auto=format&fit=crop",
    "https://images.unsplash.com/photo-1535254973040-607b474cb50d?q=80&w=1600&auto=format&fit=crop",
    "https://images.unsplash.com/photo-1563241527-3004b7be0ffd?q=80&w=1600&auto=format&fit=crop",
    "https://images.unsplash.com/photo-1591886960571-74d43a9d4166?q=80&w=1600&auto=format&fit=crop",
    "https://images.unsplash.com/photo-1525310072745-f49212b5ac6d?q=80&w=1600&auto=format&fit=crop",
    "https://images.unsplash.com/photo-1519225421980-715cb0215aed?q=80&w=1600&auto=format&fit=crop",
    "https://images.unsplash.com/photo-1465495976277-4387d4b0b4c6?q=80&w=1600&auto=format&fit=crop",
    "https://images.unsplash.com/photo-1511285560929-80b456fea0bc?q=80&w=1600&auto=format&fit=crop",
    "https://images.unsplash.com/photo-1507504031003-b417219a0fde?q=80&w=1600&auto=format&fit=crop",
    "https://images.unsplash.com/photo-1527061011665-3652c757a4d4?q=80&w=1600&auto=format&fit=crop",
    "https://images.unsplash.com/photo-1544816155-12df9643f363?q=80&w=1600&auto=format&fit=crop",
    "https://images.unsplash.com/photo-1508610048659-a06b669e3321?q=80&w=1600&auto=format&fit=crop",
    "https://images.unsplash.com/photo-1518895949257-7621c3c786d7?q=80&w=1600&auto=format&fit=crop",
    "https://images.unsplash.com/photo-1561181286-d3fee7d55364?q=80&w=1600&auto=format&fit=crop"
]

def replace_lh3_in_file(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Find all unique lh3 URLs
    lh3_urls = list(set(re.findall(r'https://lh3\.googleusercontent\.com/[^\s\'"]+', content)))
    
    if not lh3_urls:
        print(f"No lh3 URLs in {os.path.basename(filepath)}")
        return

    count = 0
    for idx, url in enumerate(lh3_urls):
        replacement = high_res_images[idx % len(high_res_images)]
        content = content.replace(url, replacement)
        count += 1
        
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Replaced {count} low-res/lh3 image URLs in {os.path.basename(filepath)} with 4K Unsplash floral photography.")

for filename in os.listdir(directory):
    if filename.endswith(".html"):
        replace_lh3_in_file(os.path.join(directory, filename))

print("Image quality upgrade script complete.")
