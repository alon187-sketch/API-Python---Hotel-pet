from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '<h1>Página Inicial</h1><p>Servidor Flask rodando com sucesso!</p>'

@app.route('/contato')
def contato():
    return '<h1>Página de Contato</h1><p>Entre em contato pelo e-mail: contato@exemplo.com</p>'

if __name__ == '__main__':
    app.run(debug=True, port=8000)