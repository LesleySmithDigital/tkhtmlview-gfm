# test_gfm.py
import pytest
import tkinter as tk
from tkhtmlview import HTMLScrolledText
import tkinter.font as tkfont

@pytest.fixture
def widget():
    root = tk.Tk()
    w = HTMLScrolledText(root)
    w.pack(fill="both", expand=True)
    root.update_idletasks()
    yield w
    root.destroy()  # ← always runs, even if the test fails

def test_strikethrough(widget):
    widget.set_html("<p><del>struck</del></p>")
    pos = widget.search("struck", "1.0", stopindex="end")
    assert pos, "text 'struck' not found"
    for t in widget.tag_names(pos):
        try:
            f = tkfont.Font(font=widget.tag_cget(t, "font"))
            if f.cget("overstrike"):
                return  # passed
        except tk.TclError:
            pass
    pytest.fail(f"No overstrike at {pos}")

def test_blockquote_indent(widget):
    widget.set_html("<blockquote><p>quoted</p></blockquote>")
    tags = widget.tag_names("1.1")
    has_lmargin = False
    for t in tags:
        try:
            if int(widget.tag_cget(t, "lmargin1")) > 0:
                has_lmargin = True
                break
        except tk.TclError:
            pass
    assert has_lmargin

def test_hr_renders(widget):
    widget.set_html("<hr>")
    content = widget.get("1.0", "end-1c")
    assert "─" in content   