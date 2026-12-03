# Suresh Kumar Business Advisory - December 2026 Business Notes (HTML email)

Responsive, table-based HTML email with inline CSS, built from the supplied desktop (1440px) and mobile (375px) design references.

## File structure
```
newsletter.html            Final email (commented, readable source)
IMAGE_ASSETS/              logo.png, hero.png, cashflow.png, operations.png, planning.png
CTA_PAGES/                 overview.html, cashflow.html, operations.html, planning.html
Email_QA_Matrix.csv        Test matrix (9 environments)
Compatibility_Summary.pdf  Test summary
EVIDENCE/                  Browser screenshots (320/375/480/600/800/1440) + test_results.json
tests/run_tests.py         Script that reproduces the browser checks
COMPLETION_NOTE.txt        Repository link, tests actually run, limitations
README.md                  This file
```

## Setup
1. Keep `newsletter.html`, `IMAGE_ASSETS/` and `CTA_PAGES/` in the same folder (paths are relative: `IMAGE_ASSETS/...`, `CTA_PAGES/...`).
2. Open `newsletter.html` in any browser. No build step.
3. Optional: reproduce checks with `pip install playwright && playwright install chromium && python tests/run_tests.py`.

## How it is built
- Nested `role="presentation"` tables, max container width 600px, `<h1>` for the headline, `<h2>` for section headings.
- All base CSS is inline. The only embedded CSS is two media queries: **600px** (editorial rows stack, image above text) and **480px** (18px padding, 28px headline).
- No external stylesheets, JavaScript, Flexbox, CSS Grid or frameworks.
- Palette and type follow the spec (Arial, 36/28px headline, 16px body, 20px section headings, 14px bold CTAs).
- Descriptive alt text on all five images. Buttons are table cells with `bgcolor` plus inline styles.

## Compatibility
| Environment | Result |
|---|---|
| Chromium 158 (headless) at 320, 375, 480, 600, 800, 1440px | PASS (no horizontal overflow, all images load, 4/4 local links resolve) |
| Gmail | NOT_TESTED |
| Outlook | NOT_TESTED |
| Apple Mail | NOT_TESTED |

HTML size: see `Compatibility_Summary.pdf` (well under 100KB, images excluded). Browser results are previews only and are **not** email-client certification.

## Limitations
- Gmail, Outlook and Apple Mail were not tested. Test before any live send.
- Paths are local/relative. **Before real delivery, host images and CTA pages on an absolute HTTPS URL** (for example `https://example.com/IMAGE_ASSETS/logo.png`) and replace every `src` and `href`; email clients do not load relative paths from your computer.
- Rounded button corners may appear square in desktop Outlook (it ignores `border-radius`). The fill and text remain correct.
- Rendering uses Arial; a different default font may wrap the headline differently from the reference image.
- No minified copy was produced (optional in the brief).
