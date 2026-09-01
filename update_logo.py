import os
import re

directory = r"d:\project 2\Florist & Wedding Decoration Service"

nav_logo_old = """<a class="font-display-lg text-headline-md md:text-headline-md text-primary dark:text-primary-fixed tracking-widest uppercase no-underline hover:opacity-80 transition-opacity duration-300" href="index.html">
                Floréa
            </a>"""

nav_logo_new = """<a class="inline-flex items-center gap-3 font-display-lg text-headline-md md:text-headline-md text-primary dark:text-primary-fixed tracking-widest uppercase no-underline hover:opacity-85 transition-opacity duration-300 group" href="index.html">
    <svg class="w-8 h-8 md:w-9 md:h-9 shrink-0 transition-transform duration-500 group-hover:rotate-45" viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg">
        <defs>
            <linearGradient id="floreaGoldNav" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#F3E5AB" />
                <stop offset="30%" stop-color="#D4AF37" />
                <stop offset="70%" stop-color="#AA7C11" />
                <stop offset="100%" stop-color="#735C00" />
            </linearGradient>
            <linearGradient id="floreaGoldLightNav" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#FFF3C4" />
                <stop offset="50%" stop-color="#E9C349" />
                <stop offset="100%" stop-color="#D4AF37" />
            </linearGradient>
        </defs>
        <circle cx="50" cy="50" r="46" stroke="url(#floreaGoldNav)" stroke-width="1.5" stroke-dasharray="4 2" opacity="0.6"/>
        <circle cx="50" cy="50" r="42" stroke="url(#floreaGoldNav)" stroke-width="1"/>
        <g transform="translate(50, 50)">
            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldNav)" opacity="0.9"/>
            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldNav)" opacity="0.9" transform="rotate(45)"/>
            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldNav)" opacity="0.9" transform="rotate(90)"/>
            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldNav)" opacity="0.9" transform="rotate(135)"/>
            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldNav)" opacity="0.9" transform="rotate(180)"/>
            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldNav)" opacity="0.9" transform="rotate(225)"/>
            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldNav)" opacity="0.9" transform="rotate(270)"/>
            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldNav)" opacity="0.9" transform="rotate(315)"/>
            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightNav)" opacity="0.95" transform="rotate(22.5)"/>
            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightNav)" opacity="0.95" transform="rotate(67.5)"/>
            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightNav)" opacity="0.95" transform="rotate(112.5)"/>
            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightNav)" opacity="0.95" transform="rotate(157.5)"/>
            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightNav)" opacity="0.95" transform="rotate(202.5)"/>
            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightNav)" opacity="0.95" transform="rotate(247.5)"/>
            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightNav)" opacity="0.95" transform="rotate(292.5)"/>
            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightNav)" opacity="0.95" transform="rotate(337.5)"/>
            <circle cx="0" cy="0" r="7" fill="#0B2013" stroke="url(#floreaGoldNav)" stroke-width="1.5"/>
            <circle cx="0" cy="0" r="3.5" fill="url(#floreaGoldNav)"/>
        </g>
    </svg>
    <span>Floréa</span>
</a>"""

footer_logo_old = """<a href="index.html" class="font-display-lg text-[42px] sm:text-[48px] text-[#d4af37] mb-4 sm:mb-6 hover:opacity-80 transition-opacity leading-none">Floréa</a>"""

footer_logo_new = """<a href="index.html" class="inline-flex items-center gap-3 font-display-lg text-[42px] sm:text-[48px] text-[#d4af37] mb-4 sm:mb-6 hover:opacity-85 transition-opacity leading-none group">
    <svg class="w-10 h-10 sm:w-12 sm:h-12 shrink-0 transition-transform duration-500 group-hover:rotate-45" viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg">
        <defs>
            <linearGradient id="floreaGoldFooter" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#F3E5AB" />
                <stop offset="30%" stop-color="#D4AF37" />
                <stop offset="70%" stop-color="#AA7C11" />
                <stop offset="100%" stop-color="#735C00" />
            </linearGradient>
            <linearGradient id="floreaGoldLightFooter" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#FFF3C4" />
                <stop offset="50%" stop-color="#E9C349" />
                <stop offset="100%" stop-color="#D4AF37" />
            </linearGradient>
        </defs>
        <circle cx="50" cy="50" r="46" stroke="url(#floreaGoldFooter)" stroke-width="1.5" stroke-dasharray="4 2" opacity="0.6"/>
        <circle cx="50" cy="50" r="42" stroke="url(#floreaGoldFooter)" stroke-width="1"/>
        <g transform="translate(50, 50)">
            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldFooter)" opacity="0.9"/>
            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldFooter)" opacity="0.9" transform="rotate(45)"/>
            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldFooter)" opacity="0.9" transform="rotate(90)"/>
            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldFooter)" opacity="0.9" transform="rotate(135)"/>
            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldFooter)" opacity="0.9" transform="rotate(180)"/>
            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldFooter)" opacity="0.9" transform="rotate(225)"/>
            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldFooter)" opacity="0.9" transform="rotate(270)"/>
            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldFooter)" opacity="0.9" transform="rotate(315)"/>
            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightFooter)" opacity="0.95" transform="rotate(22.5)"/>
            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightFooter)" opacity="0.95" transform="rotate(67.5)"/>
            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightFooter)" opacity="0.95" transform="rotate(112.5)"/>
            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightFooter)" opacity="0.95" transform="rotate(157.5)"/>
            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightFooter)" opacity="0.95" transform="rotate(202.5)"/>
            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightFooter)" opacity="0.95" transform="rotate(247.5)"/>
            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightFooter)" opacity="0.95" transform="rotate(292.5)"/>
            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightFooter)" opacity="0.95" transform="rotate(337.5)"/>
            <circle cx="0" cy="0" r="7" fill="#0B2013" stroke="url(#floreaGoldFooter)" stroke-width="1.5"/>
            <circle cx="0" cy="0" r="3.5" fill="url(#floreaGoldFooter)"/>
        </g>
    </svg>
    <span>Floréa</span>
</a>"""

login_logo_old = """<a class="font-display-lg text-3xl sm:text-4xl text-primary dark:text-primary-fixed tracking-widest uppercase inline-block hover:opacity-80 transition-opacity" href="index.html">Floréa</a>"""

register_logo_old = """<a class="font-display-lg text-4xl text-primary tracking-widest uppercase inline-block hover:opacity-80 transition-opacity" href="index.html">Floréa</a>"""

auth_logo_new = """<a class="inline-flex items-center justify-center gap-3 font-display-lg text-3xl sm:text-4xl text-primary dark:text-primary-fixed tracking-widest uppercase hover:opacity-85 transition-opacity duration-300 group" href="index.html">
    <svg class="w-8 h-8 sm:w-9 sm:h-9 shrink-0 transition-transform duration-500 group-hover:rotate-45" viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg">
        <defs>
            <linearGradient id="floreaGoldAuth" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#F3E5AB" />
                <stop offset="30%" stop-color="#D4AF37" />
                <stop offset="70%" stop-color="#AA7C11" />
                <stop offset="100%" stop-color="#735C00" />
            </linearGradient>
            <linearGradient id="floreaGoldLightAuth" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#FFF3C4" />
                <stop offset="50%" stop-color="#E9C349" />
                <stop offset="100%" stop-color="#D4AF37" />
            </linearGradient>
        </defs>
        <circle cx="50" cy="50" r="46" stroke="url(#floreaGoldAuth)" stroke-width="1.5" stroke-dasharray="4 2" opacity="0.6"/>
        <circle cx="50" cy="50" r="42" stroke="url(#floreaGoldAuth)" stroke-width="1"/>
        <g transform="translate(50, 50)">
            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldAuth)" opacity="0.9"/>
            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldAuth)" opacity="0.9" transform="rotate(45)"/>
            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldAuth)" opacity="0.9" transform="rotate(90)"/>
            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldAuth)" opacity="0.9" transform="rotate(135)"/>
            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldAuth)" opacity="0.9" transform="rotate(180)"/>
            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldAuth)" opacity="0.9" transform="rotate(225)"/>
            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldAuth)" opacity="0.9" transform="rotate(270)"/>
            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldAuth)" opacity="0.9" transform="rotate(315)"/>
            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightAuth)" opacity="0.95" transform="rotate(22.5)"/>
            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightAuth)" opacity="0.95" transform="rotate(67.5)"/>
            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightAuth)" opacity="0.95" transform="rotate(112.5)"/>
            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightAuth)" opacity="0.95" transform="rotate(157.5)"/>
            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightAuth)" opacity="0.95" transform="rotate(202.5)"/>
            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightAuth)" opacity="0.95" transform="rotate(247.5)"/>
            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightAuth)" opacity="0.95" transform="rotate(292.5)"/>
            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightAuth)" opacity="0.95" transform="rotate(337.5)"/>
            <circle cx="0" cy="0" r="7" fill="#0B2013" stroke="url(#floreaGoldAuth)" stroke-width="1.5"/>
            <circle cx="0" cy="0" r="3.5" fill="url(#floreaGoldAuth)"/>
        </g>
    </svg>
    <span>Floréa</span>
</a>"""

for filename in os.listdir(directory):
    if filename.endswith(".html"):
        filepath = os.path.join(directory, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        
        orig_content = content
        
        # Replace Nav logo
        if nav_logo_old in content:
            content = content.replace(nav_logo_old, nav_logo_new)
        
        # Replace Footer logo
        if footer_logo_old in content:
            content = content.replace(footer_logo_old, footer_logo_new)
            
        # Replace Login logo
        if login_logo_old in content:
            content = content.replace(login_logo_old, auth_logo_new)
            
        # Replace Register logo
        if register_logo_old in content:
            content = content.replace(register_logo_old, auth_logo_new)

        if content != orig_content:
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"Updated logo in {filename}")

print("Logo update script completed.")
