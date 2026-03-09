from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    data = {"title": "Bienvenidos", "message": "¡Hola desde Flask!"}
    return render_template('index.html', data=data)

@app.route('/capstone')
def capstone():
    data = {
        "title": "Proyecto Capstone",
        "description": "Lista de tareas:",
        "items": ["Diseñar base de datos", "Crear API", "Conectar Front-End"]
    }
    return render_template('capstone.html', **data)

if __name__ == '__main__':
    app.run(debug=True)