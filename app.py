from flask import Flask, request, jsonify, Response
import xml.etree.ElementTree as ET
from legacy_system import LegacySystemSimulator
from crypto_utils import encrypt_data, decrypt_data
import functools

app = Flask(__name__)
legacy = LegacySystemSimulator()

# Autenticação Simples (Token no Header) [cite: 62, 64]
def require_auth(f):
    @functools.wraps(f)
    def decorated(*args, **kwargs):
        auth_token = request.headers.get('Authorization')
        if auth_token != "Bearer token-secreto-123":
            return jsonify({"erro": "Nao autorizado"}), 401
        return f(*args, **kwargs)
    return decorated

# 1. POST /api/clientes [cite: 21]
@app.route('/api/clientes', methods=['POST'])
@require_auth
def cadastrar_cliente():
    data = request.json
    
    # Validação simples [cite: 26]
    if not data or 'nome' not in data or 'cpf' not in data:
        return jsonify({"erro": "Dados incompletos"}), 400

    # Criptografar dados sensíveis (CPF) [cite: 28, 53]
    cpf_encrypted = encrypt_data(data['cpf'])

    # Converter JSON para XML (Montagem manual ou lib) [cite: 16, 27]
    xml_payload = f"""
    <CadastroCliente>
        <nome>{data['nome']}</nome>
        <email>{data.get('email', '')}</email>
        <cpf>{cpf_encrypted}</cpf>
    </CadastroCliente>
    """

    # Enviar ao legado e receber resposta [cite: 30]
    xml_response = legacy.process_xml_request(xml_payload)

    # Converter XML de resposta do legado para JSON [cite: 18]
    try:
        root = ET.fromstring(xml_response)
        response_data = {
            "status": root.find('status').text,
            "id_gerado": root.find('id').text,
            "mensagem": root.find('mensagem').text
        }
        return jsonify(response_data), 201
    except Exception as e:
        return jsonify({"erro": "Erro ao processar resposta do legado"}), 500

# 2. GET /api/clientes/<id> [cite: 33]
@app.route('/api/clientes/<id>', methods=['GET'])
@require_auth
def consultar_cliente(id):
    # Gerar XML de requisição [cite: 37]
    xml_payload = f"<ConsultaCliente><id>{id}</id></ConsultaCliente>"

    # Enviar ao legado [cite: 38]
    xml_response_enc = legacy.process_xml_request(xml_payload)

    # Processar resposta e Descriptografar [cite: 39, 54]
    try:
        root = ET.fromstring(xml_response_enc)
        cpf_cipher = root.find('cpf_secreto').text
        cpf_plain = decrypt_data(cpf_cipher) # Descriptografa o dado vindo do legado
        
        response_data = {
            "id": root.find('id').text,
            "nome": root.find('nome').text,
            "email": root.find('email').text,
            "cpf": cpf_plain 
        }
        return jsonify(response_data), 200
    except Exception as e:
        return jsonify({"erro": "Erro na leitura do legado"}), 500

if __name__ == '__main__':
    # Em produção, usaria gunicorn e contexto SSL.
    # Para o exercício, roda local na porta 5000.
    app.run(host='0.0.0.0', port=5000, debug=True)