from flask import Flask, render_template, request, redirect, session
import os

from services.image_service import process_image, compress_image, get_metadata

app = Flask(__name__)
app.secret_key = "secret"

UPLOAD_FOLDER = "static/uploads"


# -------------------------
# UPLOAD PAGE
# -------------------------

@app.route("/", methods=["GET","POST"])
def upload():

    if request.method == "POST":

        file = request.files["image"]

        path = os.path.join(UPLOAD_FOLDER, file.filename)

        file.save(path)

        session["image_path"] = path

        return redirect("/features")

    return render_template("upload.html")


# -------------------------
# FEATURES PAGE
# (Metadata + Compression)
# -------------------------

@app.route("/features", methods=["GET","POST"])
def features():

    path = session.get("image_path")

    metadata = get_metadata(path)

    compressed_size = None

    if request.method == "POST":

        # compression form
        if request.form.get("compress"):

            quality = int(request.form.get("quality",50))

            output = compress_image(path, quality)

            session["output"] = output

            size = os.path.getsize(output) / 1024

            compressed_size = round(size,2)

            return render_template(
                "features.html",
                metadata=metadata,
                compressed_size=compressed_size
            )

        # feature selection
        feature = request.form["feature"]

        session["feature"] = feature

        return redirect("/settings")

    return render_template(
        "features.html",
        metadata=metadata,
        compressed_size=compressed_size
    )


# -------------------------
# SETTINGS PAGE
# -------------------------

@app.route("/settings", methods=["GET","POST"])
def settings():

    feature = session.get("feature")

    if request.method == "POST":

        brightness = int(request.form.get("brightness",50))
        angle = int(request.form.get("angle",90))
        width = int(request.form.get("width",300))
        height = int(request.form.get("height",300))

        path = session["image_path"]

        output = process_image(
            path,
            feature,
            brightness,
            angle,
            width,
            height
        )

        session["output"] = output

        return redirect("/result")

    return render_template(
        "settings.html",
        feature=feature
    )


# -------------------------
# RESULT PAGE
# -------------------------

@app.route("/result", methods=["GET","POST"])
def result():

    output = session.get("output")
    original = session.get("image_path")

    compressed_size = None

    if request.method == "POST":

        quality = int(request.form.get("quality",50))

        output = compress_image(output, quality)

        session["output"] = output

        size = os.path.getsize(output) / 1024

        compressed_size = round(size,2)

    return render_template(
        "result.html",
        output=output,
        original=original,
        compressed_size=compressed_size
    )


# -------------------------
# RUN APP
# -------------------------

if __name__ == "__main__":
    app.run(debug=True)