import os
import cv2
from flask import Blueprint, render_template, request, send_file, url_for, current_app
from models.image_model import db, Image
from utils.image_filters import grayscale, blur, edge_detection
from utils.validators import allowed_file

image_bp = Blueprint("image_bp", __name__)

# Home Page
@image_bp.route('/')
def index():
    return render_template("index.html")


# Upload + Process
@image_bp.route('/upload', methods=['POST'])
def upload():
    file = request.files.get('image')
    filter_type = request.form.get("filter")

    if not file or not allowed_file(file.filename):
        return "Invalid File", 400

    # Save original
    original_path = os.path.join(current_app.config['UPLOAD_FOLDER'], file.filename)
    file.save(original_path)

    img = cv2.imread(original_path)

    # Apply filter
    if filter_type == "gray":
        processed = grayscale(img)
    elif filter_type == "blur":
        processed = blur(img)
    elif filter_type == "edge":
        processed = edge_detection(img)
    else:
        processed = img

    processed_filename = f"{filter_type}_{file.filename}"
    processed_path = os.path.join(current_app.config['PROCESSED_FOLDER'], processed_filename)

    cv2.imwrite(processed_path, processed)

    # Save in DB
    new_image = Image(
        original_path=original_path,
        processed_path=processed_path,
        filter_type=filter_type
    )

    db.session.add(new_image)
    db.session.commit()

    return render_template(
        "preview.html",
        original=url_for('static', filename='uploads/' + file.filename),
        processed=url_for('static', filename='processed/' + processed_filename)
    )


# Download
@image_bp.route('/download/<filename>')
def download(filename):
    file_path = os.path.join(current_app.config['PROCESSED_FOLDER'], filename)

    if not os.path.exists(file_path):
        return "File not found", 404

    return send_file(file_path, as_attachment=True)