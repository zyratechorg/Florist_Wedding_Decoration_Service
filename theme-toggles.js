document.addEventListener('DOMContentLoaded', () => {
    const html = document.documentElement;

    // Theme Toggle Logic
    const themeBtn = document.getElementById('theme-toggle');
    const initTheme = () => {
        if (localStorage.getItem('theme') === 'dark' || (!('theme' in localStorage) && window.matchMedia('(prefers-color-scheme: dark)').matches)) {
            html.classList.add('dark');
        } else {
            html.classList.remove('dark');
        }
    };
    initTheme();

    const toggleTheme = () => {
        html.classList.toggle('dark');
        localStorage.setItem('theme', html.classList.contains('dark') ? 'dark' : 'light');
    };

    if (themeBtn) {
        themeBtn.addEventListener('click', toggleTheme);
    }

    // RTL Toggle Logic
    const rtlBtn = document.getElementById('rtl-toggle');
    if (localStorage.getItem('dir') === 'rtl') {
        html.setAttribute('dir', 'rtl');
    }

    const toggleRTL = () => {
        const currentDir = html.getAttribute('dir');
        const newDir = currentDir === 'rtl' ? 'ltr' : 'rtl';
        html.setAttribute('dir', newDir);
        localStorage.setItem('dir', newDir);
    };

    if (rtlBtn) {
        rtlBtn.addEventListener('click', toggleRTL);
    }

    // Mobile & Tablet Menu Drawer Management
    let mobileMenu = document.getElementById('mobile-menu');
    if (!mobileMenu) {
        mobileMenu = document.createElement('div');
        mobileMenu.id = 'mobile-menu';
        mobileMenu.className = 'fixed inset-0 z-[100] bg-[#0c1a11]/95 dark:bg-[#060e08]/98 backdrop-blur-2xl flex flex-col justify-between p-8 text-white transition-all duration-300 transform -translate-y-full opacity-0 pointer-events-none';
        
        const rawPath = window.location.pathname.split('/').pop() || 'index.html';
        const path = rawPath === '' ? 'index.html' : rawPath;

        mobileMenu.innerHTML = `
            <div class="flex items-center justify-between border-b border-[#d4af37]/30 pb-6">
                <a href="index.html" class="flex items-center gap-3 font-display-lg text-2xl text-[#d4af37] tracking-widest uppercase">
                    <svg class="w-7 h-7 shrink-0" viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg">
                        <defs>
                            <linearGradient id="floreaGoldMob" x1="0%" y1="0%" x2="100%" y2="100%">
                                <stop offset="0%" stop-color="#F3E5AB" />
                                <stop offset="30%" stop-color="#D4AF37" />
                                <stop offset="70%" stop-color="#AA7C11" />
                                <stop offset="100%" stop-color="#735C00" />
                            </linearGradient>
                            <linearGradient id="floreaGoldLightMob" x1="0%" y1="0%" x2="100%" y2="100%">
                                <stop offset="0%" stop-color="#FFF3C4" />
                                <stop offset="50%" stop-color="#E9C349" />
                                <stop offset="100%" stop-color="#D4AF37" />
                            </linearGradient>
                        </defs>
                        <circle cx="50" cy="50" r="46" stroke="url(#floreaGoldMob)" stroke-width="1.5" stroke-dasharray="4 2" opacity="0.6"/>
                        <circle cx="50" cy="50" r="42" stroke="url(#floreaGoldMob)" stroke-width="1"/>
                        <g transform="translate(50, 50)">
                            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldMob)" opacity="0.9"/>
                            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldMob)" opacity="0.9" transform="rotate(45)"/>
                            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldMob)" opacity="0.9" transform="rotate(90)"/>
                            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldMob)" opacity="0.9" transform="rotate(135)"/>
                            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldMob)" opacity="0.9" transform="rotate(180)"/>
                            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldMob)" opacity="0.9" transform="rotate(225)"/>
                            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldMob)" opacity="0.9" transform="rotate(270)"/>
                            <path d="M 0 0 C -12 -18 -16 -34 0 -40 C 16 -34 12 -18 0 0 Z" fill="url(#floreaGoldMob)" opacity="0.9" transform="rotate(315)"/>
                            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightMob)" opacity="0.95" transform="rotate(22.5)"/>
                            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightMob)" opacity="0.95" transform="rotate(67.5)"/>
                            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightMob)" opacity="0.95" transform="rotate(112.5)"/>
                            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightMob)" opacity="0.95" transform="rotate(157.5)"/>
                            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightMob)" opacity="0.95" transform="rotate(202.5)"/>
                            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightMob)" opacity="0.95" transform="rotate(247.5)"/>
                            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightMob)" opacity="0.95" transform="rotate(292.5)"/>
                            <path d="M 0 0 C -8 -12 -10 -24 0 -28 C 10 -24 8 -12 0 0 Z" fill="url(#floreaGoldLightMob)" opacity="0.95" transform="rotate(337.5)"/>
                            <circle cx="0" cy="0" r="7" fill="#0B2013" stroke="url(#floreaGoldMob)" stroke-width="1.5"/>
                            <circle cx="0" cy="0" r="3.5" fill="url(#floreaGoldMob)"/>
                        </g>
                    </svg>
                    <span>Floréa</span>
                </a>
                <button id="close-mobile-menu" class="text-white hover:text-[#d4af37] p-2 focus:outline-none transition-colors" aria-label="Close Navigation Menu">
                    <span class="material-symbols-outlined text-3xl">close</span>
                </button>
            </div>
            
            <nav class="flex flex-col space-y-6 my-auto text-center font-serif text-2xl">
                <a href="index.html" class="transition-all duration-300 ${path === 'index.html' ? 'text-[#d4af37] font-bold underline underline-offset-8 scale-105' : 'text-white/90 hover:text-[#d4af37]'}">Home</a>
                <a href="home2.html" class="transition-all duration-300 ${path === 'home2.html' ? 'text-[#d4af37] font-bold underline underline-offset-8 scale-105' : 'text-white/90 hover:text-[#d4af37]'}">Alternative Home</a>
                <a href="services.html" class="transition-all duration-300 ${path === 'services.html' ? 'text-[#d4af37] font-bold underline underline-offset-8 scale-105' : 'text-white/90 hover:text-[#d4af37]'}">Services</a>
                <a href="gallery.html" class="transition-all duration-300 ${path === 'gallery.html' ? 'text-[#d4af37] font-bold underline underline-offset-8 scale-105' : 'text-white/90 hover:text-[#d4af37]'}">Gallery</a>
                <a href="blog.html" class="transition-all duration-300 ${path === 'blog.html' ? 'text-[#d4af37] font-bold underline underline-offset-8 scale-105' : 'text-white/90 hover:text-[#d4af37]'}">Blog</a>
            </nav>

            <div class="flex flex-col gap-4 border-t border-[#d4af37]/30 pt-6">
                <div class="flex justify-center space-x-4 mb-2">
                    <button id="mobile-theme-btn" class="px-4 py-2 text-xs font-label-sm uppercase tracking-widest border border-[#d4af37]/40 text-[#d4af37] hover:bg-[#d4af37]/10 rounded-full flex items-center gap-2">
                        <span class="material-symbols-outlined text-sm">dark_mode</span> Toggle Theme
                    </button>
                    <button id="mobile-rtl-btn" class="px-4 py-2 text-xs font-label-sm uppercase tracking-widest border border-[#d4af37]/40 text-[#d4af37] hover:bg-[#d4af37]/10 rounded-full">
                        Toggle RTL
                    </button>
                </div>
                <a href="register.html" class="w-full text-center border border-[#d4af37] text-[#d4af37] py-3.5 font-label-sm uppercase tracking-wider hover:bg-[#d4af37] hover:text-black transition-colors rounded-sm">Sign Up</a>
                <a href="booking.html" class="w-full text-center bg-[#d4af37] text-black py-3.5 font-label-sm uppercase tracking-wider hover:bg-white transition-colors shadow-lg font-semibold rounded-sm">Enquire Now</a>
            </div>
        `;
        document.body.appendChild(mobileMenu);

        // Bind mobile inner theme/RTL toggles
        document.getElementById('mobile-theme-btn')?.addEventListener('click', toggleTheme);
        document.getElementById('mobile-rtl-btn')?.addEventListener('click', toggleRTL);
    }

    const openMenu = () => {
        mobileMenu.classList.remove('-translate-y-full', 'opacity-0', 'pointer-events-none');
        mobileMenu.classList.add('translate-y-0', 'opacity-100', 'pointer-events-auto');
        document.body.style.overflow = 'hidden';
    };

    const closeMenu = () => {
        mobileMenu.classList.remove('translate-y-0', 'opacity-100', 'pointer-events-auto');
        mobileMenu.classList.add('-translate-y-full', 'opacity-0', 'pointer-events-none');
        document.body.style.overflow = '';
    };

    // Attach listeners to open / close buttons
    const closeBtn = document.getElementById('close-mobile-menu');
    if (closeBtn) closeBtn.addEventListener('click', closeMenu);

    // Attach click listener to any mobile menu trigger button
    const menuTriggers = document.querySelectorAll('#mobile-menu-btn, button.md\\:hidden, button.lg\\:hidden, button.xl\\:hidden');
    menuTriggers.forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            openMenu();
        });
    });

    // Close mobile menu on nav link click
    mobileMenu.querySelectorAll('a').forEach(link => {
        link.addEventListener('click', closeMenu);
    });
});
