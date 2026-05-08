from flask import Flask
from flask_socketio import SocketIO, emit

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

@socketio.on("connect")
def handle_connect():
    emit("message", {"data": "Connected"})

@socketio.on("new_task")
def handle_task(data):
    emit("update", data, broadcast=True)

if __name__ == "__main__":
    socketio.run(app, debug=True)
