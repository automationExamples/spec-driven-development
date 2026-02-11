from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
import uuid

app = Flask(__name__)
CORS(app)


# Holds items in a map by id and a list for ordered listing; supports clear() for tests
class TaskRepo:
    def __init__(self):
        self._by_id = {}
        self._order = []

    def clear(self):
        self._by_id.clear()
        self._order.clear()

    def add(self, item):
        uid = item["id"]
        self._by_id[uid] = item
        self._order.append(uid)

    def get(self, tid):
        return self._by_id.get(tid)

    def drop(self, item):
        uid = item["id"]
        del self._by_id[uid]
        self._order.remove(uid)

    def list_all(self):
        return [self._by_id[uid] for uid in self._order]


tasks = TaskRepo()


# Build one new item dict
def _build_item(title, description=None, status="pending"):
    uid = str(uuid.uuid4())
    return {
        "id": uid,
        "title": title,
        "description": description if description is not None else "",
        "status": status,
        "created_at": datetime.utcnow().isoformat(),
    }


# Mutate item with payload keys
def _patch(item, payload):
    for key in ("title", "description", "status"):
        if key in payload:
            item[key] = payload[key]


# Public Task type for code that imports it
class Task:
    def __init__(self, title, description=None, status="pending"):
        self.id = str(uuid.uuid4())
        self.title = title
        self.description = description or ""
        self.status = status
        self.created_at = datetime.utcnow().isoformat()

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "created_at": self.created_at,
        }

    def update(self, data):
        if "title" in data:
            self.title = data["title"]
        if "description" in data:
            self.description = data["description"]
        if "status" in data:
            self.status = data["status"]


@app.route("/api/tasks", methods=["POST"])
def create_task():
    body = request.get_json()
    if not body or "title" not in body:
        return jsonify({"error": "Title is required"}), 400
    entry = _build_item(
        title=body["title"],
        description=body.get("description"),
        status=body.get("status", "pending"),
    )
    tasks.add(entry)
    return jsonify(entry), 201


@app.route("/api/tasks", methods=["GET"])
def list_tasks():
    return jsonify(tasks.list_all()), 200


@app.route("/api/tasks/<task_id>", methods=["GET"])
def get_task(task_id):
    entry = tasks.get(task_id)
    if entry is None:
        return jsonify({"error": "Task not found"}), 404
    return jsonify(entry), 200


@app.route("/api/tasks/<task_id>", methods=["PUT"])
def update_task(task_id):
    entry = tasks.get(task_id)
    if entry is None:
        return jsonify({"error": "Task not found"}), 404
    body = request.get_json()
    if not body:
        return jsonify({"error": "No data provided"}), 400
    _patch(entry, body)
    return jsonify(entry), 200


@app.route("/api/tasks/<task_id>", methods=["DELETE"])
def delete_task(task_id):
    entry = tasks.get(task_id)
    if entry is None:
        return jsonify({"error": "Task not found"}), 404
    tasks.drop(entry)
    return jsonify({"message": "Task deleted successfully"}), 200


@app.route("/", methods=["GET"])
def health_check():
    return jsonify({"status": "ok", "message": "Task Management API is running"}), 200


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
