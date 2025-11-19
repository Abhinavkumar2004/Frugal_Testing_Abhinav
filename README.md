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

```
automation/
  run_automation.py          # main script
  automation_logs.txt        # textual log of all steps and timestamps
  screenshots/
    initial-state.png
    error-state.png
    success-state.png
    dropdown_logic.png
    password_strength.png
  video/
    automation_video.mp4     # stitched run (Chromium headless capture)
    raw/                     # intermediate assets (safe to delete)
```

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
2. Capture mandated screenshots (`error-state.png`, `success-state.png`, `dropdown_logic.png`, `password_strength.png` + initial reference).
3. Write logs to `automation_logs.txt`.
4. Produce `automation_video.mp4` using ffmpeg (auto-installed through Playwright).

## Packaging Checklist

1. **Source Code**: zip the full project or push to GitHub as `Frugal_SE_Assignment_<YourName>`.
2. **Google Drive Folder**:  
   ```
   <YourName>_Frugal_SE_Assignment/
     1_Project_Source_Code/
     2_Screen_Recording/automation_video.mp4
     3_Screenshots/*.png
     4_Logs/automation_logs.txt
     5_Social_Media_Proof/
   ```
3. **Screenshots**: include UI shots + evidence of following Frugal Testing’s social accounts (per PDF brief).
4. **Word Document**: name exactly `<YourName><CollegeName><RollNumber>.docx`, add:
   - Personal info + consent answers (Q1–Q5, Sections A & B prompts from the PDF).
   - Links to GitHub repo and Google Drive folder.
   - Any additional answers/screenshots requested in the homework (Sections 3–20).
5. **Automation Video**: upload `automation/video/automation_video.mp4`.

## Notes & Next Steps
- Provide your actual details (name, college, roll number, LinkedIn, etc.) when generating the Word document and social proof screenshots. A template `.docx` can be created via `python-docx` if desired.
- If you need to regenerate screenshots or video, **delete** existing files in `automation/screenshots` or `automation/video` first to avoid stale assets.
- Consider adding a `requirements.txt` and `package.json` (if extending tooling) before pushing to GitHub for reproducibility.

Happy testing! Let me know if you need help tailoring the Word document or packaging everything for Drive/GitHub submission.

