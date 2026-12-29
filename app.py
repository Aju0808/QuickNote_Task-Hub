from flask import Flask, render_template

app = Flask(__name__)

# Interns will uncomment their own Blueprint registration below:

from routes.todo import todo_bp
# from routes.notes import notes_bp
app.register_blueprint(todo_bp)
# app.register_blueprint(notes_bp)

# from routes.todo import todo_bp
from routes.notes import notes_bp
# app.register_blueprint(todo_bp)
app.register_blueprint(notes_bp)


@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
