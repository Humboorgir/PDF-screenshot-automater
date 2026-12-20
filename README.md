## Screenshot automater

Simple script that automates the process of screenshotting a PDF's slides.
Useful if you're viewing PDF's from a specific application that disables downloads.
Takes around a minute to screenshot +200 pages.

### How it works

Run the script, open your PDF viewer, press "CTRL + S" and wait until the script's done.
Takes a screenshot, then emulates a left arrow button press (typically used to jump to the next slide in a PDF), repeats until you interrupt the app.
Use `main.py` to take screenshots.
Use `crop_screenshots.py` to crop all screenshots if needed.
