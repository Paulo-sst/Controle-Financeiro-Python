from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)

# Arquivo para salvar as transações
ARQUIVO_DADOS = 'transacoes.json'

# Carrega transações do arquivo (se existir)
def carregar_transacoes():
    if os.path.exists(ARQUIVO_DADOS):
        with open(ARQUIVO_DADOS, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

# Salva transações no arquivo
def salvar_transacoes(transacoes):
    with open(ARQUIVO_DADOS, 'w', encoding='utf-8') as f:
        json.dump(transacoes, f, ensure_ascii=False, indent=2)

transacoes = carregar_transacoes()

# Rota para servir o index.html
@app.route('/')
def index():
    with open('index.html', 'r', encoding='utf-8') as f:
        return f.read()

# Rota para servir o CSS
@app.route('/style.css')
def css():
    with open('style.css', 'r', encoding='utf-8') as f:
        from flask import Response
        return Response(f.read(), mimetype='text/css')

# Rota para servir o JavaScript
@app.route('/script.js')
def js():
    with open('script.js', 'r', encoding='utf-8') as f:
        from flask import Response
        return Response(f.read(), mimetype='application/javascript')

@app.route('/transacoes', methods=['GET'])
def get_transacoes():
    """Retorna todas as transações"""
    return jsonify(transacoes)

@app.route('/transacoes', methods=['POST'])
def add_transacao():
    """Adiciona uma nova transação"""
    nova = request.json
    transacoes.append(nova)
    salvar_transacoes(transacoes)
    return jsonify(nova), 201

@app.route('/transacoes/<int:index>', methods=['DELETE'])
def delete_transacao(index):
    """Deleta uma transação pelo índice"""
    if 0 <= index < len(transacoes):
        removida = transacoes.pop(index)
        salvar_transacoes(transacoes)
        return jsonify(removida), 200
    return jsonify({"erro": "Transação não encontrada"}), 404

@app.route('/transacoes/limpar', methods=['DELETE'])
def limpar_transacoes():
    """Limpa todas as transações"""
    global transacoes
    transacoes = []
    salvar_transacoes(transacoes)
    return jsonify({"mensagem": "Todas as transações foram removidas"}), 200

if __name__ == '__main__':
    print("=" * 50)
    print("🚀 Servidor rodando em http://127.0.0.1:5000")
    print("📊 Controle Financeiro Full Stack")
    print("👉 Acesse no navegador: http://127.0.0.1:5000")
    print("=" * 50)
    app.run(debug=True, port=5000)  