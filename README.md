# Grace Community Church — Website

Static website built with [Python Pelican](https://getpelican.com), hosted on GitHub Pages, with a browser-based WYSIWYG editor ([Decap CMS](https://decapcms.org)) so the pastor can write and publish notes without touching code.

---

## Quick Reference

| Task | Command |
|------|---------|
| Preview locally | `make serve` → open http://localhost:8000 |
| Build only | `make html` |
| Clean build | `make clean` |

---

## First-Time Setup (Do This Once)

### Step 1 — Prerequisites

You need **Python 3.10+** and **Git** installed. Verify:

```bash
python --version
git --version
```

### Step 2 — Clone & Install

```bash
# Clone your repo (after creating it on GitHub)
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME

# Create a virtual environment (recommended)
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# Install Pelican and tools
pip install -r requirements.txt
```

### Step 3 — Customize the Church Info

Edit these files and replace every placeholder with your real information:

**`pelicanconf.py`**
- `SITENAME` — your church's name
- `CHURCH_TAGLINE` — your tagline
- `TIMEZONE` — your local timezone (e.g. `America/Chicago`)

**`publishconf.py`**
- `SITEURL` — your GitHub Pages URL (see Step 5 for the format)

**`themes/church/templates/base.html`**
- Footer: address, phone number, email, service times

**`themes/church/templates/home.html`**
- Hero section service times (or match them to base.html)

**`content/pages/`** — Edit all five `.md` page files with your real content.

---

### Step 4 — Push to GitHub

```bash
# In your project folder
git init                         # skip if you cloned
git add .
git commit -m "Initial church site setup"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```

---

### Step 5 — Enable GitHub Pages

1. Go to your repo on GitHub → **Settings** → **Pages**
2. Under **Source**, select **Deploy from a branch**
3. Branch: **gh-pages** | Folder: **/ (root)** → Save
4. Your site will be live at:
   ```
   https://YOUR_USERNAME.github.io/YOUR_REPO_NAME/
   ```
5. Copy that URL into `publishconf.py` as `SITEURL`.
6. Commit and push that change — the Action will rebuild automatically.

> **Note:** On the first push, GitHub Actions will build and push to the `gh-pages` branch automatically. The first deploy may take 1–2 minutes.

---

### Step 6 — Set Up the WYSIWYG Editor (Decap CMS)

This lets the pastor write "Notes from the Pastor" right in the browser — no code required. It works by committing directly to your GitHub repo, which triggers an automatic rebuild.

#### 6a — Create a GitHub OAuth App

1. Go to **GitHub → Settings → Developer settings → OAuth Apps → New OAuth App**
2. Fill in:
   - **Application name:** `[Church Name] CMS`
   - **Homepage URL:** `https://YOUR_USERNAME.github.io/YOUR_REPO_NAME`
   - **Authorization callback URL:** `https://YOUR_USERNAME.github.io/YOUR_REPO_NAME/`
3. Click **Register application**
4. Copy the **Client ID** (you'll need it next)
5. Click **Generate a new client secret** — save it somewhere safe *(you won't see it again)*

#### 6b — Add the Client ID to the CMS Config

Edit `content/extra/admin/config.yml`:

```yaml
backend:
  name: github
  repo: YOUR_USERNAME/YOUR_REPO_NAME     # ← your actual repo
  branch: main
  auth_type: pkce
  app_id: YOUR_CLIENT_ID_HERE            # ← paste the Client ID from Step 6a
```

> **Note:** The Client *Secret* does NOT go here and should not be committed to your repo. For the PKCE auth flow used here, only the Client ID is needed.

#### 6c — Commit and Push

```bash
git add content/extra/admin/config.yml
git commit -m "Configure Decap CMS"
git push
```

#### 6d — Log In and Test

1. Navigate to: `https://YOUR_USERNAME.github.io/YOUR_REPO_NAME/admin/`
2. Click **Login with GitHub**
3. Authorize the OAuth App
4. You'll see the CMS editor — try creating a new "Pastor's Note"
5. When you click **Publish**, it commits to GitHub, and within ~60 seconds the Action rebuilds and the note appears on the site

---

## Day-to-Day: Publishing a Pastor's Note

1. Go to `https://YOUR_USERNAME.github.io/YOUR_REPO_NAME/admin/`
2. Log in with GitHub (stays logged in)
3. Click **"New Note"**
4. Write in the WYSIWYG editor (supports bold, italic, headings, quotes, links)
5. Click **Publish** in the top right
6. Wait ~60 seconds → the note appears on the live site

---

## Editing Page Content

The five main pages are simple Markdown files in `content/pages/`. Edit them directly (in VS Code, GitHub's editor, or any text editor), commit, and push — the Action rebuilds automatically.

```
content/pages/
├── home.md       ← landing page dynamic content
├── about.md      ← About Our Church
├── pastor.md     ← About the Pastor
├── mission.md    ← Mission Statement
└── ministries.md ← Ministries
```

---

## Project Structure

```
church-site/
├── pelicanconf.py          Dev settings
├── publishconf.py          Production settings (GitHub Pages URL)
├── requirements.txt        Python dependencies
├── Makefile                Shortcut commands
├── .github/
│   └── workflows/
│       └── deploy.yml      Auto-deploy on push to main
├── content/
│   ├── pages/              Static pages (About, Pastor, Mission, etc.)
│   ├── notes/              Pastor's blog posts (managed by Decap CMS)
│   └── extra/
│       └── admin/          Decap CMS files (copied to /admin/ in output)
└── themes/
    └── church/
        ├── templates/      Jinja2 HTML templates
        └── static/
            └── css/
                └── style.css
```

---

## Adding Images

Place images in `content/images/` (create that folder). Reference them in Markdown:

```markdown
![Alt text]({static}/images/your-photo.jpg)
```

Decap CMS also has a built-in media uploader — files are committed to `content/images/`.

---

## Changing the Church Name / Colors

- **Name & tagline:** `pelicanconf.py` → `SITENAME` and `CHURCH_TAGLINE`
- **Colors:** `themes/church/static/css/style.css` → `:root` CSS variables at the top
- **Service times:** `themes/church/templates/base.html` (footer) and `home.html` (service card)
- **Address / phone / email:** `themes/church/templates/base.html` footer
