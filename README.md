# pachasolve.com

Static website for Pacha Environmental Solutions LLC, served by GitHub Pages from the `docs/` folder.

## Editing

- Page content: `src/pages/*.html` (one file per page; `index.html` is the home page)
- Styles: `src/assets/css/site.css`
- Header, footer, page titles and descriptions: `build.py`

After editing, rebuild and commit:

```sh
python3 build.py
git add -A && git commit -m "Update site" && git push
```

GitHub Pages republishes automatically within a minute or two.

In page files, put `{{root}}` in front of internal links (for example `href="{{root}}contact/"`) so they work from every page.

## Forms

The contact form and the Insights sign-up post directly to the existing Google Forms, so responses and email notifications arrive exactly as before. If a question is added to either Google Form, its `entry.NNN` field name needs adding to the matching page.

## Licence

Copyright (c) 2026 Pacha Environmental Solutions LLC. All rights reserved. No permission is granted to copy or reuse any part of this repository or website; see [LICENSE](LICENSE).
