import os
import re

directory = r"d:\project 2\Florist & Wedding Decoration Service"

def fix_services_html():
    filepath = os.path.join(directory, "services.html")
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Standardize section headings font color to text-primary dark:text-primary-fixed
    content = content.replace(
        'class="font-headline-lg text-headline-lg-mobile md:text-headline-lg text-secondary mb-6"',
        'class="font-headline-lg text-3xl sm:text-4xl md:text-5xl font-serif text-primary dark:text-primary-fixed mb-6 leading-tight"'
    )
    content = content.replace(
        'class="font-headline-lg text-headline-lg-mobile md:text-headline-lg text-secondary mb-4"',
        'class="font-headline-lg text-3xl sm:text-4xl md:text-5xl font-serif text-primary dark:text-primary-fixed mb-4 leading-tight"'
    )

    # Standardize paragraph text sizes, line heights, and margins
    # Replace lead paragraph style
    content = re.sub(
        r'class="font-body-lg text-body-lg text-on-surface-variant mb-6"',
        'class="font-body-lg text-base sm:text-lg text-on-surface-variant dark:text-surface-variant leading-relaxed mb-6 font-light"',
        content
    )
    # Replace secondary paragraph style
    content = re.sub(
        r'class="font-body-md text-body-md text-on-surface-variant mb-8"',
        'class="font-body-md text-base sm:text-lg text-on-surface-variant dark:text-surface-variant leading-relaxed mb-8 font-light"',
        content
    )

    # Standardize process step titles & text
    content = content.replace(
        'class="font-headline-md text-body-lg text-secondary mb-3"',
        'class="font-headline-md text-xl font-serif text-primary dark:text-primary-fixed mb-3"'
    )
    content = content.replace(
        '<p class="font-body-md text-on-surface-variant">',
        '<p class="font-body-md text-sm sm:text-base text-on-surface-variant dark:text-surface-variant leading-relaxed font-light">'
    )

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    print("Standardized services.html text styles & spacing.")

fix_services_html()
