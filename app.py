from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/success/<name>')
def success(name):
    return render_template('success.html', name=name)

@app.route('/login', methods=['POST', 'GET'])
def login():
    if request.method == 'POST':
        user = request.form.get('nm', '').strip()
        if not user:
            return render_template('login.html', error='Nama tidak boleh kosong!')
        return redirect(url_for('success', name=user))

    user = request.args.get('nm', '').strip()
    if user:
        return redirect(url_for('success', name=user))
    return render_template('login.html')

if __name__ == '__main__':
    app.run(debug=True)
