from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
import uuid

app = Flask(__name__)
CORS(app)

tasks = []


class Task:
    # Initialize task with title, optional description and status
    def __init__(self, title, description=None, status="pending"):
        self.id = str(uuid.uuid4())
        self.title = title
        self.description = description or ""
        self.status = status
        self.created_at = datetime.utcnow().isoformat()
    
    # Convert task object to dictionary
    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "created_at": self.created_at
        }
    
    # Update task fields from provided data
    def update(self, data):
        if "title" in data:
            self.title = data["title"]
        if "description" in data:
            self.description = data["description"]
        if "status" in data:
            self.status = data["status"]


# Find and return task by ID
def find_task_by_id(task_id):
    for task in tasks:
        if task.id == task_id:
            return task
    return None


# Create a new task
@app.route("/api/tasks", methods=["POST"])
def create_task():
    data = request.get_json()
    
    if not data or "title" not in data:
        return jsonify({"error": "Title is required"}), 400
    
    task = Task(
        title=data["title"],
        description=data.get("description"),
        status=data.get("status", "pending")
    )
    tasks.append(task)
    
    return jsonify(task.to_dict()), 201


# Get all tasks
@app.route("/api/tasks", methods=["GET"])
def list_tasks():
    return jsonify([task.to_dict() for task in tasks]), 200


# Get a specific task by ID
@app.route("/api/tasks/<task_id>", methods=["GET"])
def get_task(task_id):
    task = find_task_by_id(task_id)
    
    if not task:
        return jsonify({"error": "Task not found"}), 404
    
    return jsonify(task.to_dict()), 200


# Update a task by ID
@app.route("/api/tasks/<task_id>", methods=["PUT"])
def update_task(task_id):
    task = find_task_by_id(task_id)
    
    if not task:
        return jsonify({"error": "Task not found"}), 404
    
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400
    
    task.update(data)
    return jsonify(task.to_dict()), 200


# Delete a task by ID
@app.route("/api/tasks/<task_id>", methods=["DELETE"])
def delete_task(task_id):
    task = find_task_by_id(task_id)
    
    if not task:
        return jsonify({"error": "Task not found"}), 404
    
    tasks.remove(task)
    return jsonify({"message": "Task deleted successfully"}), 200


# Health check endpoint
@app.route("/", methods=["GET"])
def health_check():
    return jsonify({"status": "ok", "message": "Task Management API is running"}), 200


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
