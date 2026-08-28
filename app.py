from flask import Flask 
app = Flask(__name__)
@app.route("/")
def home():
    return """
    <h1 style='text-align:center;colour:green;'> Bhai website Live hai 🔥</h1>
    <p style ='text-align:center;colour:red;'> ye web site python se bani hai </p>
    <a href ='/about' style='display:block; text-align:center;'> about page pe jaa </a>
    """
@app.route("/about")
def about():
    return"<h2>main python developer hu 😎 </h2>"
app.run(debug=True)


   