from flask import Flask, request, render_template_string, render_template, jsonify

app = Flask(__name__)

@app.route('/profile/<username>')
def profile(username):
    template = f'''
    <!DOCTYPE html>
    <html>
    <head><title>Profile - {username}</title></head>
    <body>
        <h1>Welcome, {username}!</h1>
        <p>This is your profile page.</p>
    </body>
    </html>
    '''
    return render_template_string(template)

@app.route('/search')
def search():
    query = request.args.get('q', '')
    template = f'''
    <!DOCTYPE html>
    <html>
    <head><title>Search</title></head>
    <body>
        <h1>Search Results</h1>
        <p>You searched for: {query}</p>
        <div id="results"></div>
    </body>
    </html>
    '''
    return render_template_string(template)

@app.route('/feedback')
def feedback():
    name = request.args.get('name', 'Anonymous')
    return render_template_string('<h1>Thank you, {{ name|safe }}!</h1>', name=name)
