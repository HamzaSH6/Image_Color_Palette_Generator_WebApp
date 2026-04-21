from flask import Flask, render_template, request, redirect, url_for, flash
import numpy as np
from PIL import Image

# Flask Init
app = Flask(__name__)
app.secret_key = "demo_secret_key_123"


# Function to Convert RGB to Hex Colors
def rgb_to_hex(rgb):
    color_code = '#{:02x}{:02x}{:02x}'.format(rgb[0], rgb[1], rgb[2])
    return color_code


# Index Route
@app.route("/")
def index():
    top_colors = request.args.getlist("top_colors")
    appearance = request.args.getlist("appearance")
    percentage = request.args.getlist("percentage")
    return render_template("index.html", top_colors=top_colors, appearance=appearance, percentage=percentage, zip=zip)


# Upload Image Color Extraction Route
@app.route('/upload', methods=['GET', 'POST'])
def upload():
    try:
        if request.method == 'POST':
            image_file = request.files['image']

            # Loads image and convert to NumPy array
            image = Image.open(image_file).convert('RGB')
            img_array = np.array(image)

            # Reshapes to a list of RGB pixels
            pixels = img_array.reshape(-1, img_array.shape[2])

            # Extracts unique colors
            unique_colors, counts = np.unique(pixels, axis=0, return_counts=True)

            # Gets the top 10 most frequent colors
            top_indices = np.argsort(counts)[::-1][:10]
            top_colors = unique_colors[top_indices]
            top_hex = [rgb_to_hex(c) for c in top_colors]
            all_hex_codes = [rgb_to_hex(color) for color in pixels]

            appearance_list = []
            percentage_list = []
            for color in top_hex:
                unique_counts = all_hex_codes.count(color)
                percentage = (unique_counts / len(all_hex_codes)) * 100
                appearance_list.append(unique_counts)
                percentage_list.append(round(percentage, 6))

            flash("Extracted Top 10 Colors from the Image Successfully", "success")
            return redirect(url_for("index", top_colors=top_hex, appearance=appearance_list, percentage=percentage_list))

    except Exception as e:
        flash(f"Error occurred: {e}", "error")
        return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
