## Screenshot automater

Simple script that automates the process of screenshotting a PDF's slides. <br/>
Useful if you're viewing PDF's from a specific application that disables downloads. <br/>
Takes less than 2 minutes to screenshot +200 pages.

### How it works

Run the script, open your PDF viewer, press "CTRL + S" and wait until the script's done. <br/>
Takes a screenshot, then emulates a left arrow button press (typically used to jump to the next slide in a PDF), repeats until you interrupt the app. <br/>

- Use `main.py` to take screenshots. <br/>
- Use `crop_screenshots.py` to crop all screenshots if needed. <br/>
- Use force-fullscreen.ahk to force fullscreen on any application. Install AutoHotKey, run the script, then open your desired program and press F12.
