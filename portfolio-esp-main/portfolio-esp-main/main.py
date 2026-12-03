from flask import Flask, render_template, request

app = Flask(__name__)

# Página de contenidos en ejecución
@app.route('/')
def index():
    return render_template('index.html')

# Habilidades dinámicas y formulario de feedback
@app.route('/', methods=['POST'])
def process_form():
    button_python = request.form.get('button_python')
    button_discord = request.form.get('button_discord')
    button_html = request.form.get('button_html')
    button_db = request.form.get('button_db')
    
    email = request.form.get('email')
    text = request.form.get('text')
    message_sent = False

    if email and text:
        message_sent = True
        with open('feedback.txt', 'a', encoding='utf-8') as f:
            f.write(f"Email: {email} | Mensaje: {text}\n")

    return render_template(
        'index.html',
        button_python=button_python,
        button_discord=button_discord,
        button_html=button_html,
        button_db=button_db,
        message_sent=message_sent
    )

if __name__ == "__main__":
    app.run(debug=True)