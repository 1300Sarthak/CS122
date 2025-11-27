from flask import Flask, render_template, request, redirect, url_for
from database import init_db, add_message, get_all_messages


app = Flask(__name__)

# initialize database on startup
init_db()


@app.route('/')
def home():
    """Home page route."""
    return render_template('home.html')


@app.route('/add', methods=['GET', 'POST'])
def add():
    """Add message page route."""
    message_saved = False
    
    if request.method == 'POST':
        text = request.form.get('message', '').strip()
        if text:
            add_message(text)
            message_saved = True
    
    return render_template('add.html', message_saved=message_saved)


@app.route('/view')
def view():
    """View messages page route."""
    messages = get_all_messages()
    return render_template('view.html', messages=messages)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

