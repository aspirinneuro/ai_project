from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory data store for demonstration
# In a real application, you'd use a database
todos = [
    {"id": 1, "task": "Learn Flask", "completed": False},
    {"id": 2, "task": "Build an API", "completed": False}
]
next_id = 3

@app.route('/')
def hello():
    """Simple health check endpoint."""
    return jsonify(message="Welcome to the Flask API!")

@app.route('/todos', methods=['GET'])
def get_todos():
    """Retrieve all to-do items."""
    return jsonify(todos)

@app.route('/todos/<int:todo_id>', methods=['GET'])
def get_todo(todo_id):
    """Retrieve a single to-do item by ID."""
    todo = next((t for t in todos if t['id'] == todo_id), None)
    if todo:
        return jsonify(todo)
    return jsonify(message="Todo not found"), 404

@app.route('/todos', methods=['POST'])
def add_todo():
    """Add a new to-do item."""
    if not request.json or 'task' not in request.json:
        return jsonify(message="Bad Request: Missing 'task'"), 400

    global next_id
    new_todo = {
        'id': next_id,
        'task': request.json['task'],
        'completed': request.json.get('completed', False)
    }
    todos.append(new_todo)
    next_id += 1
    return jsonify(new_todo), 201

@app.route('/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    """Update an existing to-do item."""
    todo = next((t for t in todos if t['id'] == todo_id), None)
    if not todo:
        return jsonify(message="Todo not found"), 404
    
    if not request.json:
        return jsonify(message="Bad Request: Missing JSON body"), 400

    todo['task'] = request.json.get('task', todo['task'])
    todo['completed'] = request.json.get('completed', todo['completed'])
    return jsonify(todo)

@app.route('/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    """Delete a to-do item."""
    global todos
    initial_length = len(todos)
    todos = [t for t in todos if t['id'] != todo_id]
    if len(todos) < initial_length:
        return jsonify(message="Todo deleted"), 204 # 204 No Content for successful deletion
    return jsonify(message="Todo not found"), 404

if __name__ == '__main__':
    # To run: python app.py
    # By default, it runs on http://127.0.0.1:5000/
    app.run(debug=True)