from flask import Flask

app=Flask(__name__)

@app.route('/')
def home():
   return "Home page"
@app.route("/about")
def about():
   return "Calculator page"
@app.route("/contact")
def contact():
   return "Contact page"
@app.route("/add/<int:a>/<int:b>")
def add(a,b):
   return f"The sum of two no.s is {a+b}"
@app.route("/sub/<int:c>/<int:d>")
def sub(c,d):
   return f"The subtraction of two no.s is{c-d}"
@app.route("/multi/<int:e>/<int:o>")
def multi(e,o):
   return f"The multiplication of 2 no.s {e*o}"
   

 

if __name__ == "__main__":
   app.run(debug=True)