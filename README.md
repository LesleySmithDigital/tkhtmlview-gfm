<p align="center"><img src="assets/tkquill.png" width="12.5%" alt="quill"></p>

<h1 align="center">tkhtmlview-gfm</h1>

<p align="center">Display HTML with Tkinter, + GitHub Flavored Markdown support.</p>

<p align="center">Forked from 
<a href="https://github.com/rdbende/tkhtmlview">tkhtmlview
</a> by Palash Bauri.
</p>

[![MIT License](https://img.shields.io/badge/License-MIT-green.svg)](https://github.com/LesleySmithDigital/LICENSE)


## What's New

Adds rendering support for GFM features not available in upstream:

| Feature | HTML | Status |
|---------|------|--------|
| Strikethrough | `<del>` / `<s>` | ✓ |
| Blockquote | `<blockquote>` | ✓ |
| Horizontal rule | `<hr>` | ✓ |
| Task lists | `<input type="checkbox">` | ✓ (visual only) |
| Tables | `<table>` | ✓ |
| Text alignment | `align="center"` / `text-align` | ✓ |


<p align="center">
<img src="assets/gfm_test.png" width="auto" alt="new features">
</p>

## Installation

```bash
pip install tkhtmlview-gfm
```

## Usage

```python
import tkinter as tk
from tkhtmlview import HTMLScrolledText

root = tk.Tk()
w = HTMLScrolledText(root)
w.pack(fill="both", expand=True)
root.update_idletasks()   # ← forces the widget to compute its real size
w.set_html("""
<p>Normal <del>struck</del> text</p>
<blockquote><p>Quoted</p></blockquote>
<hr>
<ul><li>☐ Task</li><li>☑ Done</li></ul>
<h1 align="center">Centered</h1>
""")

root.mainloop()
```

### Handle Live Resize

Bind <Configure> to re-render (debounced so it doesn't fire 50 times per drag):

**Example:**
```python
_configure_job = None

def on_configure(event):
    global _configure_job
    if _configure_job is not None:
        preview.after_cancel(_configure_job)
    _configure_job = preview.after(200, render_preview)

preview.bind("<Configure>", on_configure) 

# Now when you drag the window edge, the HR (and any other width-dependent rendering) updates ~200 ms after you stop dragging.
```

TL;DR: **root.update_idletasks()** before **set_html** fixes the initial render. The <Configure> binding handles resize. The fallback in the parser is a safety net, which gives you a reasonable line.

## Known Limitations

- Task list checkboxes are visual only (not interactive)
- " hr " is rendered as a row of ─ characters (not a true line)
- text-align: justify falls back to left (Tkinter limitation)
- No CSS margin/padding/border support

## Development

```
git clone https://github.com/LesleySmithDigital/tkhtmlview-gfm.git
cd tkhtmlview-gfm
pip install -e .
pytest tests/test_gfm.py   
```

## Testing

```bash
pip install pytest
pytest tests/test_gfm.py   
```

## License
MIT

## Credits
Based on [tkhtmlview](https://github.com/rdbende/tkhtmlview) by Palash Bauri(MIT License).

## Author

- [@LesleySmithDigital](https://www.github.com/LesleySmithDigital)
