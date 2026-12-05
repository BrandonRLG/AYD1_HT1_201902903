from flask import Flask, jsonify

app = Flask(__name__)
app.json.ensure_ascii = False


@app.route("/")
def favorita():
    return jsonify({
        "nombre": "Brandon René López García",
        "album_favorito": "Celebrando a una Leyenda (En Vivo)"
    })


if __name__ == "__main__":
    app.run(port=5000)