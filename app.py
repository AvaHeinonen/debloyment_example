from flask import Flask, jsonify, send_from_directory

app = Flask(__name__, static_folder="static")


@app.get("/")
def home():
    return send_from_directory(app.static_folder, "index.html")


@app.get("/api/title")
def get_title():
    return jsonify(title="The button changed the title!")


if __name__ == "__main__":
    app.run(debug=True)
