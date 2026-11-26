from flask import Flask, request, jsonify
from flask_cors import CORS
import yt_dlp

app = Flask(__name__)

CORS(app, origins=["https://writovo.com"])

@app.route("/")
def home():
    return "Writovo Backend Working!"

@app.route("/api")
def api():
    url = request.args.get("url", "")

    if not url or "tiktok.com" not in url:
        return jsonify({"error": "Valid TikTok URL required"}), 400

    try:
        options = {
            "quiet": True,
            "no_warnings": True,
            "skip_download": True,
            "format": "best",
        }

        with yt_dlp.YoutubeDL(options) as ydl:
            info = ydl.extract_info(url, download=False)

        return jsonify({
            "title": info.get("title", "TikTok Video"),
            "author": info.get("uploader", ""),
            "thumbnail": info.get("thumbnail", ""),
            "video_nowm": info.get("url", ""),
            "video_hd": info.get("url", ""),
            "audio": ""
        })

    except Exception:
        return jsonify({"error": "Unable to process this TikTok video"}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
