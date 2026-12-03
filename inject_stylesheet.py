# project goals:
# read the text of all files in a folder
# look for custom stlye.css line
# if missing, replace the place line line before </head>

from pathlib import Path

# my custom style.css content
LINK = '<link rel="stylesheet" href="style.css">'

# step 1: loop over .html files in its current folder
for page in Path(".").glob("*.html"):
    # step 2: read the files text into new variable
    old_html_text = page.read_text(encoding="utf-8")

    # step 3: if style.css is already there, skip file
    if "style.css" in old_html_text:
        continue

    # step 4: make new text with link added at the end of <head>
    # make a new variable with changed text
    new_html_text = old_html_text.replace("</head>", LINK + "\n" + "</head>")

    # step 5: write the new text from variable into the file
    # then print changed file
    page.write_text(new_html_text, encoding="utf-8")
    print(f"Updated {page}")
