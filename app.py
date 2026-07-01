from flask import Flask, render_template, request, redirect

app = Flask(__name__)

tasks = []

@app.route('/')
def home():
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        task = request.form['task']
        tasks.append(task)
        return redirect('/')
    return render_template('add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    if request.method == 'POST':
        tasks[id] = request.form['task']
        return redirect('/')
    return render_template('edit.html', task=tasks[id], id=id)

@app.route('/delete/<int:id>')
def delete(id):
    tasks.pop(id)
    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)