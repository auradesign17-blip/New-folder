# CashFlow Realty — Advance Booking of Rentals (ABO)

A modern, escrow-based platform connecting property owners and investors through short-term rental cash flow financing.

## Features

✓ **8 Pages** — Home, How it Works, For Owners, For Investors, Risk Disclosure, Terms, Privacy, Contact  
✓ **Responsive Design** — Mobile-first, works on all devices  
✓ **Zero Build** — Pure HTML/CSS/JavaScript, no dependencies  
✓ **Easy Deploy** — One-click deployment to GitHub Pages  

## File Structure

```
├── index.html              Homepage
├── how-it-works.html       ABO process explanation
├── owners.html             For property owners
├── investors.html          For investors
├── risk.html               Risk disclosure (required)
├── terms.html              Terms & conditions summary
├── privacy.html            Privacy policy summary
├── contact.html            Contact & onboarding form
├── assets/
│   ├── styles.css          All styling (dark theme, responsive)
│   └── app.js              Navigation helper (active link detection)
├── DEPLOY_GITHUB_PAGES.md  Deployment guide
└── README.md               This file
```

## Quick Start

### 1. **Local Preview**
```powershell
cd "C:\Users\Admin\Desktop\New folder"
Start-Process index.html
```

### 2. **Deploy to GitHub Pages**
See [DEPLOY_GITHUB_PAGES.md](DEPLOY_GITHUB_PAGES.md) for step-by-step instructions.

Quick version:
```powershell
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR_USERNAME/cashflow-realty-site.git
git branch -M main
git push -u origin main
```

Then enable Pages in repository Settings.

## Customization

### Update Contact
Edit [contact.html](contact.html) — change email/WhatsApp links or add a backend service.

### Update Content
All text is in individual HTML files. Simply edit the text content while preserving the structure.

### Styling
All CSS is in [assets/styles.css](assets/styles.css). Color variables at the top:
```css
:root {
  --bg: #0b1220;         /* Background color */
  --accent: #5aa7ff;     /* Primary blue */
  --accent2: #74e6c7;    /* Secondary cyan */
  --text: #e9eef7;       /* Text color */
}
```

## Tech Stack

- **HTML5** — Semantic markup
- **CSS3** — CSS Grid, Flexbox, animations
- **JavaScript (Vanilla)** — No frameworks, lightweight

## Deployment Options

- **GitHub Pages** (free, recommended) — See DEPLOY_GITHUB_PAGES.md
- **Netlify** — Drag & drop, auto-deploys from Git
- **Vercel** — Import GitHub repo, one-click deploy
- **Traditional Hosting** — Upload all files via FTP

## Browser Support

✓ Chrome, Edge, Firefox, Safari (all modern versions)

## License

All rights reserved to CashFlow Realty.

```powershell
magick convert assets/images/logo.svg -background none -resize 280x64 assets/images/logo@1x.webp
magick convert assets/images/logo.svg -background none -resize 560x128 assets/images/logo@2x.webp
magick convert assets/images/hero.svg -background none -resize 1200x560 assets/images/hero.webp
```

Or use `cwebp` (from libwebp) for more control:

```powershell
cwebp -q 80 assets/images/hero.png -o assets/images/hero.webp
```

Place the generated files at:
- `assets/images/logo@1x.webp`
- `assets/images/logo@2x.webp`
- `assets/images/hero.webp`

The site will automatically use the WebP files if present, otherwise it falls back to the SVGs.

Deployment Options
------------------

**GitHub Pages** (free, static hosting):
1. Create a GitHub repo: `mount-carmel-land-acquisition`
2. Push project files to `main` branch
3. Go to Settings > Pages > Deploy from branch > select `main`
4. Site live at `https://yourusername.github.io/mount-carmel-land-acquisition`

**Netlify** (free tier, easy setup):
1. Sign up at netlify.com
2. Drag & drop the project folder, or connect your GitHub repo
3. Site automatically deployed with HTTPS

**Vercel** (free tier, optimized for modern web):
1. Sign up at vercel.com
2. Import your GitHub repo or drag & drop folder
3. Deploy instantly with auto-scaling

**Local testing** (Windows):
```powershell
Start-Process index.html
```

or run a simple HTTP server:

```powershell
# Python
python -m http.server 8000

# or Node.js (if installed)
npx http-server
```

Then open `http://localhost:8000` in your browser.
