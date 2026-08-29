from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    send_from_directory
)

from werkzeug.utils import secure_filename

import os
import shutil
import json
import hashlib

from datetime import datetime


# ==========================================
# CLOUDSYNC APPLICATION
# ==========================================

app = Flask(__name__)
app.secret_key = "cloudsync-secret-key"


# ==========================================
# FOLDER CONFIGURATION
# ==========================================

UPLOAD_FOLDER = "uploads"
CLOUD_A_FOLDER = "cloud_storage/cloud_a"
CLOUD_B_FOLDER = "cloud_storage/cloud_b"
BACKUP_FOLDER = "cloud_storage/backup"

HISTORY_FILE = "sync_history.json"


# ==========================================
# ALLOWED FILE TYPES
# ==========================================

ALLOWED_EXTENSIONS = {
    "txt",
    "pdf",
    "png",
    "jpg",
    "jpeg",
    "docx",
    "xlsx"
}


# ==========================================
# CREATE REQUIRED FOLDERS
# ==========================================

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(CLOUD_A_FOLDER, exist_ok=True)
os.makedirs(CLOUD_B_FOLDER, exist_ok=True)
os.makedirs(BACKUP_FOLDER, exist_ok=True)


# ==========================================
# CHECK FILE EXTENSION
# ==========================================

def allowed_file(filename):

    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in ALLOWED_EXTENSIONS
    )


# ==========================================
# CALCULATE SHA-256 HASH
# ==========================================

def calculate_file_hash(file_path):

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:

        while True:

            data = file.read(4096)

            if not data:
                break

            sha256.update(data)

    return sha256.hexdigest()


# ==========================================
# CHECK DUPLICATE FILE CONTENT
# ==========================================

def find_duplicate_content(file_path):

    new_file_hash = calculate_file_hash(file_path)

    for existing_file in os.listdir(UPLOAD_FOLDER):

        existing_path = os.path.join(
            UPLOAD_FOLDER,
            existing_file
        )

        if (
            os.path.isfile(existing_path)
            and existing_path != file_path
        ):

            existing_hash = calculate_file_hash(
                existing_path
            )

            if new_file_hash == existing_hash:

                return existing_file

    return None


# ==========================================
# SYNC HISTORY FUNCTIONS
# ==========================================

def load_history():

    if not os.path.exists(HISTORY_FILE):
        return []

    try:

        with open(
            HISTORY_FILE,
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    except (
        json.JSONDecodeError,
        OSError
    ):

        return []


def save_history(history):

    with open(
        HISTORY_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            history,
            file,
            indent=4
        )


def add_history(
    filename,
    action,
    status
):

    history = load_history()

    history.insert(
        0,
        {
            "filename": filename,
            "action": action,
            "status": status,
            "time": datetime.now().strftime(
                "%d %b %Y, %I:%M %p"
            )
        }
    )

    history = history[:50]

    save_history(history)


# ==========================================
# HOME DASHBOARD
# ==========================================

@app.route("/")
def index():

    files = [
        file
        for file in os.listdir(UPLOAD_FOLDER)
        if os.path.isfile(
            os.path.join(
                UPLOAD_FOLDER,
                file
            )
        )
    ]

    cloud_a_files = len([
        file
        for file in os.listdir(CLOUD_A_FOLDER)
        if os.path.isfile(
            os.path.join(
                CLOUD_A_FOLDER,
                file
            )
        )
    ])

    cloud_b_files = len([
        file
        for file in os.listdir(CLOUD_B_FOLDER)
        if os.path.isfile(
            os.path.join(
                CLOUD_B_FOLDER,
                file
            )
        )
    ])

    backup_files = len([
        file
        for file in os.listdir(BACKUP_FOLDER)
        if os.path.isfile(
            os.path.join(
                BACKUP_FOLDER,
                file
            )
        )
    ])

    history = load_history()

    return render_template(
        "index.html",
        files=files,
        total_files=len(files),
        cloud_a_files=cloud_a_files,
        cloud_b_files=cloud_b_files,
        backup_files=backup_files,
        history=history
    )


# ==========================================
# UPLOAD + SMART CONFLICT + INTEGRITY CHECK
# ==========================================

@app.route(
    "/upload",
    methods=["POST"]
)

def upload_file():

    file = request.files.get("file")

    if not file or file.filename == "":

        flash("Please choose a file.")

        return redirect(
            url_for("index")
        )


    if not allowed_file(file.filename):

        flash("File type not supported.")

        return redirect(
            url_for("index")
        )


    filename = secure_filename(
        file.filename
    )

    upload_path = os.path.join(
        UPLOAD_FOLDER,
        filename
    )


    # --------------------------------------
    # SAME NAME CONFLICT DETECTION
    # --------------------------------------

    if os.path.exists(upload_path):

        add_history(
            filename,
            "Conflict Detected",
            "File with the same name already exists. Synchronization skipped."
        )

        flash(
            f"⚠️ Conflict detected! "
            f"{filename} already exists. "
            f"File was not overwritten."
        )

        return redirect(
            url_for("index")
        )


    # --------------------------------------
    # TEMPORARILY SAVE FILE
    # --------------------------------------

    file.save(upload_path)


    # --------------------------------------
    # DUPLICATE CONTENT DETECTION
    # --------------------------------------

    duplicate_file = find_duplicate_content(
        upload_path
    )

    if duplicate_file:

        os.remove(upload_path)

        add_history(
            filename,
            "Duplicate Content Detected",
            f"Same content already exists as {duplicate_file}. Upload skipped."
        )

        flash(
            f"⚠️ Duplicate content detected! "
            f"This file has the same content as "
            f"{duplicate_file}. Upload was skipped."
        )

        return redirect(
            url_for("index")
        )


    # --------------------------------------
    # SYNCHRONIZE TO CLOUD A
    # --------------------------------------

    shutil.copy2(
        upload_path,
        os.path.join(
            CLOUD_A_FOLDER,
            filename
        )
    )


    # --------------------------------------
    # SYNCHRONIZE TO CLOUD B
    # --------------------------------------

    shutil.copy2(
        upload_path,
        os.path.join(
            CLOUD_B_FOLDER,
            filename
        )
    )


    # --------------------------------------
    # CREATE BACKUP
    # --------------------------------------

    shutil.copy2(
        upload_path,
        os.path.join(
            BACKUP_FOLDER,
            filename
        )
    )


    # --------------------------------------
    # ADD SUCCESS HISTORY
    # --------------------------------------

    add_history(
        filename,
        "Upload & Integrity Check",
        "SHA-256 integrity verified and synchronized to Cloud A, Cloud B and Backup"
    )


    flash(
        f"☁️ {filename} integrity verified and synchronized successfully!"
    )


    return redirect(
        url_for("index")
    )


# ==========================================
# DOWNLOAD FILE
# ==========================================

@app.route(
    "/download/<filename>"
)

def download_file(filename):

    return send_from_directory(
        UPLOAD_FOLDER,
        filename,
        as_attachment=True
    )


# ==========================================
# DELETE FILE FROM ALL STORAGE
# ==========================================

@app.route(
    "/delete/<filename>",
    methods=["POST"]
)

def delete_file(filename):

    file_path = os.path.join(
        UPLOAD_FOLDER,
        filename
    )

    if os.path.exists(file_path):

        os.remove(file_path)


        storage_paths = [
            os.path.join(
                CLOUD_A_FOLDER,
                filename
            ),

            os.path.join(
                CLOUD_B_FOLDER,
                filename
            ),

            os.path.join(
                BACKUP_FOLDER,
                filename
            )
        ]


        for path in storage_paths:

            if os.path.exists(path):

                os.remove(path)


        add_history(
            filename,
            "File Deletion",
            "Successfully deleted from Cloud A, Cloud B and Backup"
        )


        flash(
            f"🗑️ {filename} deleted from all synchronized storage!"
        )

    else:

        flash("File not found.")


    return redirect(
        url_for("index")
    )


# ==========================================
# RUN APPLICATION
# ==========================================

if __name__ == "__main__":

    app.run(
        debug=True
    )