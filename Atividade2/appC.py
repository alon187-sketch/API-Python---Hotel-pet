import re
from datetime import datetime
from flask import Flask, request, render_template_string

app = Flask(__name__)

# Template da Página Inicial (Itens 4 a 8)
HTML_HOME = """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Hotel Pet - Início</title>
</head>
<body>
    <h1>Olá, {{ nome }}! Bem-vindo(a) ao Hotel Pet.</h1>
    <p><strong>Data e hora do servidor:</strong> {{ data_hora }}</p>
    
    <h2>Nossos Serviços:</h2>
    <ul>
        {% for servico in servicos %}
            <li>{{ servico }}</li>
        {% endfor %}
    </ul>

    <hr>

    <!-- Item 8: Formulário enviando dados para /contato via POST -->
    <h2>Entre em Contato</h2>
    <form action="/contato" method="POST">
        <p>
            <label for="nome">Nome:</label><br>
            <input type="text" id="nome" name="nome" placeholder="Seu nome completo">
        </p>
        <p>
            <label for="email">E-mail:</label><br>
            <input type="text" id="email" name="email" placeholder="seuemail@exemplo.com">
        </p>
        <p>
            <label for="mensagem">Mensagem:</label><br>
            <textarea id="mensagem" name="mensagem" rows="4" cols="40" placeholder="Escreva sua dúvida ou reserva..."></textarea>
        </p>
        <button type="submit">Enviar Mensagem</button>
    </form>
</body>
</html>
"""

# Template da Rota /contato (Itens 9, 10 e 11)
HTML_CONTATO = """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Hotel Pet - Contato</title>
</head>
<body>
    <h1>Atendimento Hotel Pet</h1>

    <!-- Item 11: Aviso amigável caso o acesso não seja via POST (ex: acesso direto via GET) -->
    {% if aviso_metodo %}
        <p style="color: #b45309;"><strong>Aviso:</strong> {{ aviso_metodo }}</p>
        <p><a href="/">Voltar para a página inicial e preencher o formulário</a></p>

    <!-- Item 10: Lista de erros de validação (campos vazios ou e-mail inválido) -->
    {% elif erros %}
        <p style="color: #b91c1c;"><strong>Não foi possível enviar sua mensagem. Corrija os itens abaixo:</strong></p>
        <ul>
            {% for erro in erros %}
                <li>{{ erro }}</li>
            {% endfor %}
        </ul>
        <p><a href="/">Voltar e tentar novamente</a></p>

<!-- Item 10: Confirmação com autoescape do Jinja2 nas variáveis -->
    {% elif sucesso %}
        <p style="color: #15803d;"><strong>Mensagem enviada com sucesso! Confira os dados registrados:</strong></p>
        <ul>
            <li><strong>Nome:</strong> {{ dados.nome }}</li>
            <li><strong>E-mail:</strong> {{ dados.email }}</li>
            <li><strong>Mensagem:</strong> {{ dados.mensagem }}</li>
        </ul>
        <p><a href="/">Voltar para a página inicial</a></p>
    {% endif %}
</body>
</html>
"""

@app.route('/')
def home():
    nome_usuario = request.args.get('nome') or 'Visitante'
    agora = datetime.now().strftime('%d/%m/%Y %H:%M:%S')
    lista_servicos = [
        'Hospedagem Diária e Pernoite',
        'Banho, Tosa e Hidratação',
        'Creche Recreativa (Day Care)',
        'Acompanhamento Veterinário 24h'
    ]
    return render_template_string(
        HTML_HOME,
        nome=nome_usuario,
        data_hora=agora,
        servicos=lista_servicos
    )

# Item 9 e 11: Aceita GET e POST para tratar acessos diretos sem erro 405 ou exceções no Python
@app.route('/contato', methods=['GET', 'POST'])
def contato():
    # Item 9 e 11: Confirma se a requisição utiliza POST
    if request.method != 'POST':
        return render_template_string(
            HTML_CONTATO,
            aviso_metodo=f"Método '{request.method}' não suportado para envio. Utilize o formulário na página inicial (método POST)."
        )

    # Captura segura dos campos usando .get() para evitar KeyError caso algum campo não venha na requisição
    nome = (request.form.get('nome') or '').strip()
    email = (request.form.get('email') or '').strip()
    mensagem = (request.form.get('mensagem') or '').strip()

    erros = []

    # Item 9: Validação dos campos obrigatórios
    if not nome:
        erros.append("O campo 'Nome' é obrigatório.")
    if not email:
        erros.append("O campo 'E-mail' é obrigatório.")
    elif not re.match(r'^[\w\.-]+@[\w\.-]+\.\w{2,}$', email):
        # Item 9: Validação do formato do e-mail via expressão regular
        erros.append("O formato do e-mail informado é inválido (ex: nome@dominio.com).")
    if not mensagem:
        erros.append("O campo 'Mensagem' é obrigatório.")

    # Item 10: Se houver dados ausentes ou inválidos, exibe as mensagens adequadas
    if erros:
        return render_template_string(HTML_CONTATO, erros=erros)

    # Item 10: Exibe confirmação com os dados recebidos (Jinja2 aplica autoescape automaticamente)
    dados_recebidos = {
        'nome': nome,
        'email': email,
        'mensagem': mensagem
    }
    return render_template_string(HTML_CONTATO, sucesso=True, dados=dados_recebidos)

if __name__ == '__main__':
    app.run(debug=True, port=8000)