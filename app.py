from flask import Flask, request, send_file
import yt_dlp
import uuid

app = Flask(__name__)

@app.route("/download", methods=["POST"])
def download():
    url = request.json["url"]

    name = str(uuid.uuid4())
    path = f"/tmp/{name}.mp4"

    ydl_opts = {
        "outtmpl": path,
        "format": "mp4",
        "merge_output_format": "mp4"
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    return send_file(path, as_attachment=True)

@app.route("/")
def home():
    return "API is running"

if __name__ == "__main__":
    app.run()
