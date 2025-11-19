# Frugal Registration Assignment

A responsive, accessible registration experience built for the Frugal Testing Software Engineer homework. The project focuses on clean UX, rigorous client-side validations, and fully automated verification flows.

## Features
- Mobile-first layout (360px → 1366px) with black, yellow, white palette and accessible typography.
- Inline errors with aria messaging plus aggregated alert banner.
- Country → State → City cascading dropdowns backed by static JSON (India, USA, Australia).
- Disposable email domain blocklist, country-code aware phone validation, and password strength meter (Weak/Medium/Strong).
- Confirm password live matching, terms checkbox gating, success modal, and reset action.
- Optional PHP endpoint (`submit.php`) for simulating a backend response.

## Getting Started

```bash
# 1. Serve the site (any static server works)
cd "C:\Users\abhin\OneDrive\Desktop\Frugal Testing project"
python -m http.server 8080

# 2. Open in a browser
http://localhost:8080/index.html
```

> Tip: You can also open the `index.html` file directly via the file system, but running a local server gives consistent paths for the automation suite.

## Automation Suite (Playwright + Python)

Artifacts are stored inside `automation/`:



### Prerequisites
- Python 3.12+
- Dependencies (already installed in this workspace): `playwright`, `imageio-ffmpeg`.

If you’re setting this up elsewhere:

```bash
pip install -r requirements.txt  # (generate via pip freeze if needed)
python -m playwright install
```

### Running the Suite

```bash
cd "C:\Users\abhin\OneDrive\Desktop\Frugal Testing project"
python automation/run_automation.py
```

The script will:
1. Execute Flow A (negative), Flow B (positive), Flow C (logic validation).


## Packaging Checklist

1. **Source Code**: zip the full project or push to GitHub as `Frugal_SE_Assignment_<YourName>`.



Happy testing! Let me know if you need help tailoring the Word document or packaging everything for Drive/GitHub submission.

