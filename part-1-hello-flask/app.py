from flask import Flask, render_template

app = Flask(__name__)

# --- Standard Routes ---

@app.route('/')
def home():
    """Home page - the main landing page"""
    return render_template('index.html')

@app.route('/about')
def about():
    """About page"""
    return render_template('about.html')

@app.route('/contact')
def contact():
    """Contact page"""
    return render_template('contact.html')

# --- Activity Solutions ---

# Activity 1: New Route for Services
@app.route('/services')
def services():
    return render_template('services.html')

# Activity 3: Plain Text Route
# This bypasses render_template to show how the browser handles raw strings.
@app.route('/text')
def plain_text():
    return "Hello World - This is raw text without HTML styling!"

# Activity 4: Dynamic Route
# The <name> part of the URL is captured and passed to the template.
@app.route('/hello/<name>')
def hello(name):
    return render_template('hello.html', user_name=name)

if __name__ == '__main__':
    # Activity 2: Debug mode enabled and port changed to 8080
    app.run(debug=True, port=8080)