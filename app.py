from flask import Flask, jsonify

app = Flask(__name__)
app.json.ensure_ascii = False


@app.route("/")
def favorita():
    return jsonify({
        "nombre": "Brandon René López García",
        "cancion_favorita": "OSADÍA"
    })


if __name__ == "__main__":
    app.run(port=5000)