import os

directory = r"d:\project 2\Florist & Wedding Decoration Service"

# 1. Update gallery.html hero
gallery_file = os.path.join(directory, "gallery.html")
with open(gallery_file, "r", encoding="utf-8") as f:
    g_content = f.read()

g_old = """<!-- Hero Section -->
<section class="relative h-[819px] min-h-[600px] flex items-center justify-center pt-20 overflow-hidden bg-black">
<div class="absolute inset-0 z-0">
<div class="bg-cover bg-center w-full h-full opacity-70" data-alt="A breathtaking 4K editorial photograph of an opulent floral installation exhibit." style="background-image: url('https://images.unsplash.com/photo-1526047932273-341f2a7631f9?q=80&w=2560&auto=format&fit=crop')"></div>
<!-- High contrast dark gradient overlay -->
<div class="absolute inset-0 bg-gradient-to-t from-black/90 via-black/60 to-black/65"></div>
</div>
<div class="relative z-10 text-center px-margin-mobile reveal-on-scroll">
<h1 class="font-display-lg text-4xl sm:text-6xl md:text-7xl lg:text-8xl text-white font-serif mb-6 drop-shadow-2xl leading-tight">The Gallery of Bloom</h1>
<p class="font-body-lg text-lg md:text-2xl text-white/95 max-w-2xl mx-auto drop-shadow-lg font-medium leading-relaxed">
                    A curated collection of our most breathtaking floral artistry, where nature meets editorial design.
                </p>
</div>
</section>"""

g_new = """<!-- Hero Section -->
<section class="relative min-h-[80vh] md:min-h-[85vh] flex items-center justify-center py-24 md:py-32 px-margin-mobile md:px-margin-desktop overflow-hidden bg-black">
<div class="absolute inset-0 z-0">
<div class="bg-cover bg-center w-full h-full opacity-70" data-alt="A breathtaking 4K editorial photograph of an opulent floral installation exhibit." style="background-image: url('https://images.unsplash.com/photo-1526047932273-341f2a7631f9?q=80&w=2560&auto=format&fit=crop')"></div>
<!-- High contrast dark gradient overlay -->
<div class="absolute inset-0 bg-gradient-to-t from-black/90 via-black/60 to-black/65"></div>
</div>
<div class="relative z-10 max-w-4xl mx-auto text-center px-4 reveal-on-scroll">
<span class="inline-block font-label-sm text-xs sm:text-sm text-[#d4af37] uppercase tracking-[0.25em] px-4 py-1.5 rounded-full border border-[#d4af37]/30 bg-black/50 backdrop-blur-md mb-6 font-semibold">Curated Portfolio</span>
<h1 class="font-display-lg text-4xl sm:text-6xl md:text-7xl lg:text-8xl text-white font-serif mb-6 drop-shadow-2xl leading-tight">The Gallery of Bloom</h1>
<p class="font-body-lg text-lg sm:text-xl md:text-2xl text-white/95 max-w-2xl mx-auto drop-shadow-lg font-light leading-relaxed">
    A curated collection of our most breathtaking floral artistry, where nature meets editorial design.
</p>
</div>
</section>"""

if g_old in g_content:
    g_content = g_content.replace(g_old, g_new)
    with open(gallery_file, "w", encoding="utf-8") as f:
        f.write(g_content)
    print("Updated gallery.html hero section")
else:
    print("Could not match exact gallery.html hero string, attempting regex replacement")
    import re
    g_pattern = r'<!-- Hero Section -->\s*<section class="relative h-\[819px\].*?</section>'
    g_content = re.sub(g_pattern, g_new, g_content, flags=re.DOTALL)
    with open(gallery_file, "w", encoding="utf-8") as f:
        f.write(g_content)
    print("Updated gallery.html hero section via regex")

# 2. Update blog.html hero
blog_file = os.path.join(directory, "blog.html")
with open(blog_file, "r", encoding="utf-8") as f:
    b_content = f.read()

b_old = """<!-- Hero: Floral Journal -->
<section class="relative min-h-[819px] flex items-center justify-center pt-24 px-margin-mobile md:px-margin-desktop overflow-hidden bg-black">
<div class="absolute inset-0 z-0">
<div class="w-full h-full bg-cover bg-center opacity-70" data-alt="A 4K high-end editorial photograph of a romantic botanical floral arrangement." style="background-image: url('https://images.unsplash.com/photo-1465495976277-4387d4b0b4c6?q=80&w=2560&auto=format&fit=crop')"></div>
<!-- High contrast dark gradient overlay -->
<div class="absolute inset-0 bg-gradient-to-t from-black/90 via-black/60 to-black/65"></div>
</div>
<div class="relative z-10 max-w-4xl mx-auto text-center reveal-up">
<span class="inline-block font-label-sm text-xs md:text-sm text-amber-200 uppercase tracking-[0.3em] px-4 py-1.5 rounded-full border border-amber-200/30 bg-black/40 backdrop-blur-md mb-6">Editorial Insights</span>
<h1 class="font-display-lg text-4xl sm:text-6xl md:text-7xl lg:text-8xl text-white font-serif mb-6 drop-shadow-2xl leading-tight">Floral Journal</h1>
<p class="font-body-lg text-lg md:text-2xl text-white/95 max-w-2xl mx-auto mb-10 drop-shadow-lg font-medium leading-relaxed">
                    A curated collection of thoughts, trends, and inspirations for the modern romantic. Discover the artistry behind bespoke floral design.
                </p>
<a href="#featured" class="inline-block border-b-2 border-amber-300 pb-1 cursor-pointer hover:text-amber-200 transition-colors">
<span class="font-label-sm text-sm uppercase tracking-widest text-white font-semibold drop-shadow">Read Featured Story &rarr;</span>
</a>
</div>
</section>"""

b_new = """<!-- Hero: Floral Journal -->
<section class="relative min-h-[80vh] md:min-h-[85vh] flex items-center justify-center py-24 md:py-32 px-margin-mobile md:px-margin-desktop overflow-hidden bg-black">
<div class="absolute inset-0 z-0">
<div class="w-full h-full bg-cover bg-center opacity-70" data-alt="A 4K high-end editorial photograph of a romantic botanical floral arrangement." style="background-image: url('https://images.unsplash.com/photo-1465495976277-4387d4b0b4c6?q=80&w=2560&auto=format&fit=crop')"></div>
<!-- High contrast dark gradient overlay -->
<div class="absolute inset-0 bg-gradient-to-t from-black/90 via-black/60 to-black/65"></div>
</div>
<div class="relative z-10 max-w-4xl mx-auto text-center px-4 reveal-up">
<span class="inline-block font-label-sm text-xs sm:text-sm text-[#d4af37] uppercase tracking-[0.25em] px-4 py-1.5 rounded-full border border-[#d4af37]/30 bg-black/50 backdrop-blur-md mb-6 font-semibold">Editorial Journal</span>
<h1 class="font-display-lg text-4xl sm:text-6xl md:text-7xl lg:text-8xl text-white font-serif mb-6 drop-shadow-2xl leading-tight">Floral Journal</h1>
<p class="font-body-lg text-lg sm:text-xl md:text-2xl text-white/95 max-w-2xl mx-auto mb-8 drop-shadow-lg font-light leading-relaxed">
    A curated collection of thoughts, trends, and inspirations for the modern romantic. Discover the artistry behind bespoke floral design.
</p>
<a href="#featured" class="inline-flex items-center gap-2 border-b border-[#d4af37] pb-1 cursor-pointer hover:text-[#d4af37] transition-colors">
<span class="font-label-sm text-xs sm:text-sm uppercase tracking-widest text-white font-semibold drop-shadow">Read Featured Story &rarr;</span>
</a>
</div>
</section>"""

if b_old in b_content:
    b_content = b_content.replace(b_old, b_new)
    with open(blog_file, "w", encoding="utf-8") as f:
        f.write(b_content)
    print("Updated blog.html hero section")
else:
    print("Could not match exact blog.html hero string, attempting regex replacement")
    import re
    b_pattern = r'<!-- Hero: Floral Journal -->\s*<section class="relative min-h-\[819px\].*?</section>'
    b_content = re.sub(b_pattern, b_new, b_content, flags=re.DOTALL)
    with open(blog_file, "w", encoding="utf-8") as f:
        f.write(b_content)
    print("Updated blog.html hero section via regex")

# 3. Update services.html hero
services_file = os.path.join(directory, "services.html")
with open(services_file, "r", encoding="utf-8") as f:
    s_content = f.read()

s_old = """<!-- Hero Section -->
<section class="relative h-[819px] flex items-center justify-center overflow-hidden bg-black">
<div class="absolute inset-0 z-0">
<div class="w-full h-full bg-cover bg-center" data-alt="A sunlit 4K high-end floral design studio illuminated with natural light and rare garden blooms." style="background-image: url('https://images.unsplash.com/photo-1561181286-d3fee7d55364?q=80&w=2560&auto=format&fit=crop')"></div>
<!-- High contrast dark gradient backdrop -->
<div class="absolute inset-0 bg-gradient-to-t from-black/90 via-black/60 to-black/65"></div>
</div>
<div class="relative z-10 text-center px-margin-mobile md:px-margin-desktop max-w-4xl mx-auto fade-in-up">
<h1 class="font-display-lg text-4xl sm:text-6xl md:text-7xl text-white font-serif mb-6 drop-shadow-2xl leading-tight">Our Floral Artistry</h1>
<p class="font-body-lg text-lg md:text-2xl text-white/95 max-w-2xl mx-auto drop-shadow-lg font-medium leading-relaxed">
                    Meticulously curated designs tailored to elevate your most cherished moments. 
                    We blend classical luxury with modern, organic sensibilities.
                </p>
</div>
</section>"""

s_new = """<!-- Hero Section -->
<section class="relative min-h-[80vh] md:min-h-[85vh] flex items-center justify-center py-24 md:py-32 px-margin-mobile md:px-margin-desktop overflow-hidden bg-black">
<div class="absolute inset-0 z-0">
<div class="w-full h-full bg-cover bg-center opacity-70" data-alt="A sunlit 4K high-end floral design studio illuminated with natural light and rare garden blooms." style="background-image: url('https://images.unsplash.com/photo-1561181286-d3fee7d55364?q=80&w=2560&auto=format&fit=crop')"></div>
<!-- High contrast dark gradient backdrop -->
<div class="absolute inset-0 bg-gradient-to-t from-black/90 via-black/60 to-black/65"></div>
</div>
<div class="relative z-10 max-w-4xl mx-auto text-center px-4 fade-in-up">
<span class="inline-block font-label-sm text-xs sm:text-sm text-[#d4af37] uppercase tracking-[0.25em] px-4 py-1.5 rounded-full border border-[#d4af37]/30 bg-black/50 backdrop-blur-md mb-6 font-semibold">Atelier Offerings</span>
<h1 class="font-display-lg text-4xl sm:text-6xl md:text-7xl lg:text-8xl text-white font-serif mb-6 drop-shadow-2xl leading-tight">Our Floral Artistry</h1>
<p class="font-body-lg text-lg sm:text-xl md:text-2xl text-white/95 max-w-2xl mx-auto drop-shadow-lg font-light leading-relaxed">
    Meticulously curated designs tailored to elevate your most cherished moments. We blend classical luxury with modern, organic sensibilities.
</p>
</div>
</section>"""

if s_old in s_content:
    s_content = s_content.replace(s_old, s_new)
    with open(services_file, "w", encoding="utf-8") as f:
        f.write(s_content)
    print("Updated services.html hero section")
else:
    import re
    s_pattern = r'<!-- Hero Section -->\s*<section class="relative h-\[819px\].*?</section>'
    s_content = re.sub(s_pattern, s_new, s_content, flags=re.DOTALL)
    with open(services_file, "w", encoding="utf-8") as f:
        f.write(s_content)
    print("Updated services.html hero section via regex")

# 4. Update booking.html hero
booking_file = os.path.join(directory, "booking.html")
with open(booking_file, "r", encoding="utf-8") as f:
    bk_content = f.read()

bk_old = """<!-- Hero Section -->
<header class="relative w-full min-h-[614px] flex items-center justify-center pt-24 pb-16 px-margin-mobile md:px-margin-desktop bg-black overflow-hidden">
<div class="absolute inset-0 z-0">
<div class="bg-cover bg-center w-full h-full opacity-70" data-alt="A 4K intimate luxury floral consultation atelier setting with soft morning light." style="background-image: url('https://images.unsplash.com/photo-1527061011665-3652c757a4d4?q=80&w=2560&auto=format&fit=crop')"></div>
<div class="absolute inset-0 bg-gradient-to-t from-black/90 via-black/60 to-black/65"></div>
</div>
<div class="relative z-10 text-center max-w-3xl mx-auto">
<h1 class="font-display-lg text-4xl sm:text-6xl md:text-7xl text-white font-serif mb-6 drop-shadow-2xl leading-tight">Begin Your Journey</h1>
<p class="font-body-lg text-lg md:text-2xl text-white/95 max-w-2xl mx-auto drop-shadow-lg font-medium leading-relaxed">Curating timeless floral narratives for your most treasured moments.</p>
</div>
</header>"""

bk_new = """<!-- Hero Section -->
<header class="relative min-h-[80vh] md:min-h-[85vh] flex items-center justify-center py-24 md:py-32 px-margin-mobile md:px-margin-desktop overflow-hidden bg-black">
<div class="absolute inset-0 z-0">
<div class="bg-cover bg-center w-full h-full opacity-70" data-alt="A 4K intimate luxury floral consultation atelier setting with soft morning light." style="background-image: url('https://images.unsplash.com/photo-1527061011665-3652c757a4d4?q=80&w=2560&auto=format&fit=crop')"></div>
<div class="absolute inset-0 bg-gradient-to-t from-black/90 via-black/60 to-black/65"></div>
</div>
<div class="relative z-10 max-w-4xl mx-auto text-center px-4 fade-in-up">
<span class="inline-block font-label-sm text-xs sm:text-sm text-[#d4af37] uppercase tracking-[0.25em] px-4 py-1.5 rounded-full border border-[#d4af37]/30 bg-black/50 backdrop-blur-md mb-6 font-semibold">Private Consultation</span>
<h1 class="font-display-lg text-4xl sm:text-6xl md:text-7xl lg:text-8xl text-white font-serif mb-6 drop-shadow-2xl leading-tight">Begin Your Journey</h1>
<p class="font-body-lg text-lg sm:text-xl md:text-2xl text-white/95 max-w-2xl mx-auto drop-shadow-lg font-light leading-relaxed">
    Curating timeless floral narratives for your most treasured moments. Reserve a private atelier session to bring your vision to life.
</p>
</div>
</header>"""

if bk_old in bk_content:
    bk_content = bk_content.replace(bk_old, bk_new)
    with open(booking_file, "w", encoding="utf-8") as f:
        f.write(bk_content)
    print("Updated booking.html hero section")
else:
    import re
    bk_pattern = r'<!-- Hero Section -->\s*<header class="relative w-full min-h-\[614px\].*?</header>'
    bk_content = re.sub(bk_pattern, bk_new, bk_content, flags=re.DOTALL)
    with open(booking_file, "w", encoding="utf-8") as f:
        f.write(bk_content)
    print("Updated booking.html hero section via regex")

print("Hero section standardization completed.")
