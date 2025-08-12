from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index_page():
    return '''
    <html>
        <head>
            <link rel="stylesheet" type="text/css" href="/static/style.css">
        </head>
        <body>
            <form action="/greet" method="post">
                <input type="text" name="username" placeholder="Enter your name" required>
                <button type="submit">Submit</button>
            </form>
        </body>
    </html>
    '''

@app.route("/greet", methods=["POST"])
def greet_user():
    name = request.form.get("username")
    return f"<h1>Hello, {name}!</h1>"

if __name__ == "__main__":
    app.run(debug=True)
