from datetime import datetime
from flask import Flask, request, render_template_string

app = Flask(__name__)

# Template HTML processado pelo Jinja2 (autoescape ativado por padrão)
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Hotel Pet - Início</title>
</head>
<body>
    <!-- Item 6: O Jinja2 aplica autoescape automaticamente em {{ nome }} -->
    <h1>Olá, {{ nome }}! Bem-vindo(a) ao Hotel Pet.</h1>
    
    <!-- Item 5: Data e hora atual do servidor -->
    <p><strong>Data e hora do servidor:</strong> {{ data_hora }}</p>
    
    <h2>Nossos Serviços:</h2>
    <!-- Item 5: Lista gerada por um laço 'for' no Jinja2 -->
    <ul>
        {% for servico in servicos %}
            <li>{{ servico }}</li>
        {% endfor %}
    </ul>
</body>
</html>
"""

@app.route('/')
def home():
    # Item 4: Lê o parâmetro 'nome' via GET; se não existir ou vier vazio, usa 'Visitante'
    nome_usuario = request.args.get('nome') or 'Visitante'
    
    # Item 5: Captura e formata a data/hora atual do servidor
    agora = datetime.now().strftime('%d/%m/%Y %H:%M:%S')
    
    # Item 5: Lista com serviços do Hotel Pet
    lista_servicos = [
        'Hospedagem Diária e Pernoite',
        'Banho, Tosa e Hidratação',
        'Creche Recreativa (Day Care)',
        'Acompanhamento Veterinário 24h'
    ]
    
    # Item 6: render_template_string ativa o autoescape do Jinja2 para prevenir XSS
    return render_template_string(
        HTML_TEMPLATE,
        nome=nome_usuario,
        data_hora=agora,
        servicos=lista_servicos
    )

@app.route('/contato')
def contato():
    return '<h1>Página de Contato - Hotel Pet</h1><p>E-mail: contato@hotelpet.com</p>'

if __name__ == '__main__':
    app.run(debug=True, port=8000)