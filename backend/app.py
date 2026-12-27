from flask import Flask , request, jsonify, render__template
from bussiness import get_data

app = Flask(__name__)
#app is used to create an instance of the Flask class, which represents our web application.
#(__name__) is a special variable in Python that represents the name of the current module. When we run the script directly, __name__ will be set to "__main__". This allows Flask to know where to look for resources like templates and static files.
@app.route("/")
# @app.route("/") is a decorator that defines a route for the root URL ("/") of the web application. When a user accesses this URL, the associated function (hello_world) will be executed.
           
def hello_world():
    return render_template("index.html")

@app.route("/api", methods=['GET'])
def api():
    data = get_data()

    data = {
        'data': data}
    
    return jsonify(data)

if __name__ =="__main__":


    app.run(port=8000,host='0.0.0.0',debug=True)
# app.run(port=8000, debug=True) starts the Flask development server on port 8000 and enables debug mode. Debug mode provides helpful error messages and automatically reloads the server when code changes are detected.
# host='0.0.0.0' makes the server accessible from outside the container.
