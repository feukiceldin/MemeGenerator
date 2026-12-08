from flask import Flask, request, render_template
from PIL import Image, ImageDraw, ImageFont
import io
import os
import base64

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    meme_result = None

    if request.method == "POST":
        picture = request.files.get("picture")
        lower_text = request.form.get("lower_text")
        upper_text = request.form.get("upper_text")

        if picture and picture.filename:
            meme_result = create_picture(picture, lower_text, upper_text)

    return render_template("index.html", meme = meme_result)

def create_picture(picture, lower_text, upper_text):
    pillow_img = Image.open(picture)
    draw = ImageDraw.Draw(pillow_img)
    width, height = pillow_img.size
    text_size = 40
    font = ImageFont.truetype("font.ttf", text_size)

    wrapped_upper_text = split_long_text(upper_text.upper(), draw, font, width - 60)
    wrapped_lower_text = split_long_text(lower_text.upper(), draw, font, width - 60)

    upper_box = draw.multiline_textbbox(
        (0, 0),
        wrapped_upper_text,
        font=font,
        font_size=text_size,
        align="center",
        stroke_width=4,
    )
    upper_width = upper_box[2] - upper_box[0]
    upper_x = (width - upper_width) / 2

    draw.text(
        xy = (upper_x, 20), 
        text = wrapped_upper_text,
        font=font,
        fill="white",
        stroke_fill="black",
        stroke_width=4,
        font_size = text_size,
        align="center"
    )

    lower_box = draw.multiline_textbbox(
        (0, 0),
        wrapped_lower_text,
        font=font,
        font_size=text_size,
        align="center",
        stroke_width=4,
    )
    lower_width = lower_box[2] - lower_box[0]
    lower_height = lower_box[3] - lower_box[1]
    lower_x = (width - lower_width) / 2
    lower_y = height - lower_height - 20

    draw.text(
        xy = (lower_x, lower_y), 
        text = wrapped_lower_text,
        font=font,
        fill="white",
        stroke_fill="black",
        stroke_width=4,
        font_size = text_size,
        align="center"
    )

    memory = io.BytesIO()
    pillow_img.save(memory, format="PNG")
    encoded = base64.b64encode(memory.getvalue()).decode("utf-8")

    return f"data:image/png;base64,{encoded}"

def split_long_text(text, draw, font, max_width):
    words = text.split(" ")
    lines = []
    current_line = ""

    for word in words:
        if current_line == "":
            test_line = word
        else:
            test_line = current_line + " " + word

        line_width = draw.textlength(test_line, font=font)

        if line_width <= max_width:
            current_line = test_line
        else:
            if current_line != "":
                lines.append(current_line)
            current_line = word

    if current_line != "":
        lines.append(current_line)

    final_text = ""
    for i in range(len(lines)):
        if i == 0:
            final_text = lines[i]
        else:
            final_text = final_text + "\n" + lines[i]

    return final_text

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)