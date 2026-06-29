from flask import Flask, render_template, request
import os
import cv2
import pytesseract

# Path to Tesseract OCR (Windows)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Create uploads folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/", methods=["GET", "POST"])
def index():
    extracted_text = ""
    image_path = ""

    if request.method == "POST":
        file = request.files["image"]

        if file:
            filename = file.filename
            image_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
            file.save(image_path)

            image = cv2.imread(image_path)
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

            extracted_text = pytesseract.image_to_string(gray)

    return render_template(
        "index.html",
        text=extracted_text,
        image=image_path
    )


if __name__ == "__main__":
    app.run(debug=True)