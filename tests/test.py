# test.py
import tkinter as tk
from tkhtmlview import HTMLScrolledText

root = tk.Tk()
root.title("GFM Test")
w = HTMLScrolledText(root)
w.pack(fill="both", expand=True)
root.update_idletasks()
w.set_html("""
<p>Normal <del>struck</del> text</p>

<s>strikethrough</s>

<blockquote>
<p>Quoted line 1</p>
<p>Quoted line 2</p>
</blockquote>

<hr>

<ul><li>☐ Task</li><li>☑ Done</li></ul>

<h1 align="center">Centered</h1>

<h2 style="text-align: center">CSS centered</h2>

<table><tr><th>H1</th><th>H2</th></tr><tr><td>a</td><td>b</td></tr></table>
""")

root.mainloop()   