from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

todos = [
    {"id": 1, "task": "Learn Flask", "completed": False},
    {"id": 2, "task": "Learn Frontend", "completed": False},
     {"id": 3, "task": "Learn Backend", "completed": True}
]


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/todos', methods=['GET'])
def get_todos():
    return jsonify(todos)


@app.route('/add', methods=['POST'])
def add_todo():
    new_todo = request.get_json()
    print("we received a new todo:", new_todo)

    todos.append(new_todo)

    return jsonify(new_todo), 201


#delete todo
@app.route('/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    global todos
    todos = [todo for todo in todos if todo['id'] != todo_id]
    return jsonify({"message": "Todo deleted"}), 200

#update todo
@app.route('/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):      
    updated_todo = request.get_json()
    for todo in todos:
        if todo['id'] == todo_id:
            todo.update(updated_todo)
            return jsonify(todo), 200
    return jsonify({"message": "Todo not found"}), 404

app.run(debug=True)