# Deploying CashFlow Realty to GitHub Pages

## Quick Start

1. **Initialize a Git repository** (if not already done):
   ```bash
   git init
   git add .
   git commit -m "Initial commit: CashFlow Realty website"
   ```

2. **Create a repository on GitHub**:
   - Go to [github.com/new](https://github.com/new)
   - Name it (e.g., `cashflow-realty-site`)
   - Do NOT initialize with README, .gitignore, or license (we already have these)

3. **Connect your local repo and push**:
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/cashflow-realty-site.git
   git branch -M main
   git push -u origin main
   ```

4. **Enable GitHub Pages**:
   - Go to your repository Settings → Pages
   - Under "Source", select `Deploy from a branch`
   - Select `main` branch, root directory `/`
   - Click Save

5. **Wait for deploy**:
   - GitHub Actions will automatically deploy
   - Your site will be live at: `https://YOUR_USERNAME.github.io/cashflow-realty-site/`

## Alternative: User/Org Site

If deploying to `username.github.io` (User/Organization site):
1. Name the repo `YOUR_USERNAME.github.io`
2. Push to that repo
3. Your site will be live at: `https://YOUR_USERNAME.github.io/`

## Troubleshooting

**Pages not showing?**
- Check Settings → Actions → General → Workflow permissions (ensure "Read and write permissions" is selected)
- Wait 1-2 minutes after push for deployment

**Custom domain?**
- Add `CNAME` file in root with your domain name
- Update DNS records to point to GitHub Pages

**Need to redeploy?**
- Simply commit and push changes. GitHub Actions handles the rest.

## File Structure

All content is in the root directory:
```
/
├── index.html         (homepage)
├── owners.html        (for owners)
├── investors.html     (for investors)
├── how-it-works.html  (process explanation)
├── risk.html          (risk disclosure)
├── terms.html         (terms & conditions)
├── privacy.html       (privacy policy)
├── contact.html       (contact form)
├── assets/
│   ├── styles.css     (all styling)
│   └── app.js         (JavaScript utilities)
└── DEPLOY_GITHUB_PAGES.md (this file)
```

No build step required — it's pure HTML/CSS/JS.
