def extract_title(markdown):
    lines = markdown.split("\n")
    for line in lines:
        if line.startswith("# "):
            title = line.lstrip("# ")
            title = title.strip()
            return title
    else:
        raise Exception("Markdown does not contin H1 hedder (title)")
