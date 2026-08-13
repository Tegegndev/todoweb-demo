from flask import Flask, jsonify, request

app = Flask(__name__)

todos = [{"id": 1, "task": "Learn Flask", "completed": False},
         {"id": 2, "task": "Learn Frontend", "completed": False}]

@app.route('/todos', methods=['GET'])
def get_todos():
    return jsonify(todos)


@app.route('/todos', methods=['POST'])
def add_todo():
    new_todo = request.get_json()

    todos.append(new_todo)
    return jsonify(new_todo), 201


@app.route('/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    pass

@app.route("/",methods=['get'])
def home():
    return "Welcome to flask api"

app.run(debug=True) 