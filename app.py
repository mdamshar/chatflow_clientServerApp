from flask import Flask, render_template, request, jsonify, session
import socket
import uuid

app = Flask(__name__)
app.secret_key = "chat-secret"

clients = {}

@app.route("/")
def index():
    if "user_id" not in session:
        session["user_id"] = str(uuid.uuid4())

        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.connect(("127.0.0.1", 9999))
        clients[session["user_id"]] = sock

    return render_template("index.html")

@app.route("/send", methods=["POST"])
def send_message():
    user_id = session["user_id"]
    message = request.json["message"]

    sock = clients[user_id]
    sock.send(message.encode("utf-8"))

    return jsonify({"status": "sent"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)

