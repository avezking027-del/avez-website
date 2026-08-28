from flask import Flask 
app = Flask(__name__)
@app.route("/")
def home():
    return """
    <h1 style='text-align:center;colour:green;'> Bhai website Live hai 🔥</h1>
    <p style ='text-align:center;colour:red;'> hello cse-b click on about page about page </p>
    <a href ='/about' style='display:block; text-align:center;'> about page pe jaa </a>
    """
@app.route("/about")
def about():
    return"<h2> RUTHIWK KI RAKHI KATTALEDU ANTA, EVARINA UNTE ADUGU ANI CHEPPADU😎 </h2>"
if __name__ == "__main__":
   import os
   port = int(os.environ.get("PORT", 10000))
   app.run(host="0.0.0.0", port=port)
           


   
