from flask import Flask, request, render_template # type: ignore

app = Flask(__name__)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('ph')
        password = request.form.get('password')
        event = request.form.get('event')
        return render_template('success.html', name=name, event=event)
    return render_template('register.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)