"""
Task Manager REST API
Implementation of SPECS/task-manager-api.md

Built using Claude AI for Ally Bank Assessment
Spec-driven development approach
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# In-memory storage for tasks
tasks = []
task_id_counter = 1


class Task:
    """Task model"""
    def __init__(self, title, description="", status="pending"):
        global task_id_counter
        self.id = task_id_counter
        task_id_counter += 1
        self.title = title
        self.description = description
        self.status = status  # pending, in_progress, completed
        self.created_at = datetime.now().isoformat()
        self.updated_at = datetime.now().isoformat()
    
    def to_dict(self):
        """Convert task to dictionary"""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'status': self.status,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }
    
    def update(self, title=None, description=None, status=None):
        """Update task fields"""
        if title is not None:
            self.title = title
        if description is not None:
            self.description = description
        if status is not None:
            if status not in ['pending', 'in_progress', 'completed']:
                raise ValueError("Invalid status")
            self.status = status
        self.updated_at = datetime.now().isoformat()


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'message': 'Task Manager API is running'
    }), 200


@app.route('/tasks', methods=['GET'])
def get_tasks():
    """
    Get all tasks, optionally filtered by status
    
    Query params:
        status: Filter by status (pending, in_progress, completed)
    """
    status_filter = request.args.get('status')
    
    if status_filter:
        filtered_tasks = [t for t in tasks if t.status == status_filter]
        return jsonify([t.to_dict() for t in filtered_tasks]), 200
    
    return jsonify([t.to_dict() for t in tasks]), 200


@app.route('/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    """Get a single task by ID"""
    task = next((t for t in tasks if t.id == task_id), None)
    
    if task is None:
        return jsonify({'error': 'Task not found'}), 404
    
    return jsonify(task.to_dict()), 200


@app.route('/tasks', methods=['POST'])
def create_task():
    """
    Create a new task
    
    Request body:
        title: string (required)
        description: string (optional)
        status: string (optional, default: pending)
    """
    data = request.get_json()
    
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    if 'title' not in data or not data['title'].strip():
        return jsonify({'error': 'Title is required'}), 400
    
    title = data['title']
    description = data.get('description', '')
    status = data.get('status', 'pending')
    
    # Validate status
    if status not in ['pending', 'in_progress', 'completed']:
        return jsonify({'error': 'Invalid status. Must be: pending, in_progress, or completed'}), 400
    
    task = Task(title=title, description=description, status=status)
    tasks.append(task)
    
    return jsonify(task.to_dict()), 201


@app.route('/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    """
    Update an existing task
    
    Request body:
        title: string (optional)
        description: string (optional)
        status: string (optional)
    """
    task = next((t for t in tasks if t.id == task_id), None)
    
    if task is None:
        return jsonify({'error': 'Task not found'}), 404
    
    data = request.get_json()
    
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    try:
        task.update(
            title=data.get('title'),
            description=data.get('description'),
            status=data.get('status')
        )
        return jsonify(task.to_dict()), 200
    except ValueError as e:
        return jsonify({'error': str(e)}), 400


@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """Delete a task"""
    task = next((t for t in tasks if t.id == task_id), None)
    
    if task is None:
        return jsonify({'error': 'Task not found'}), 404
    
    tasks.remove(task)
    
    return jsonify({'message': 'Task deleted successfully', 'id': task_id}), 200


@app.route('/tasks/stats', methods=['GET'])
def get_stats():
    """Get task statistics"""
    total = len(tasks)
    pending = len([t for t in tasks if t.status == 'pending'])
    in_progress = len([t for t in tasks if t.status == 'in_progress'])
    completed = len([t for t in tasks if t.status == 'completed'])
    
    return jsonify({
        'total': total,
        'pending': pending,
        'in_progress': in_progress,
        'completed': completed
    }), 200


if __name__ == '__main__':
    # Add some sample data for testing
    sample_task1 = Task(title="Complete assessment", description="Finish the Ally Bank coding assessment", status="in_progress")
    sample_task2 = Task(title="Review documentation", description="Read Flask documentation", status="pending")
    sample_task3 = Task(title="Write tests", description="Create comprehensive test suite", status="completed")
    
    tasks.extend([sample_task1, sample_task2, sample_task3])
    
    print("🚀 Task Manager API starting...")
    print("📝 Sample tasks loaded")
    print("🌐 Server running on http://localhost:5000")
    app.run(debug=True, port=5000)
