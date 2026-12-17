import pymupdf
from io import BytesIO
from html import escape


def create_pdf(content):

    buffer = BytesIO()

    writer = pymupdf.DocumentWriter(buffer)

    text = escape(content).replace("\n", "<br>")

    html = f"""
    <h1>AI Study Buddy</h1>
    <h2>Study Notes</h2>
    <p>{text}</p>
    """

    css = """
    body {
        font-family: sans-serif;
        font-size: 12pt;
        line-height: 1.5;
        color: #1E293B;
    }

    h1 {
        color: #2563EB;
        font-size: 24pt;
    }

    h2 {
        color: #475569;
        font-size: 16pt;
    }
    """

    story = pymupdf.Story(
        html=html,
        user_css=css
    )

    page = pymupdf.paper_rect("a4")
    area = page + (50, 50, -50, -50)

    more = True

    while more:

        device = writer.begin_page(page)

        more, _ = story.place(area)

        story.draw(device)

        writer.end_page()

    writer.close()

    return buffer.getvalue()