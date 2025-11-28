import xml.etree.ElementTree as ET
from crypto_utils import decrypt_data, encrypt_data

class LegacySystemSimulator:
    def process_xml_request(self, xml_string):
        """
        Simula o processamento do legado:
        1. Recebe XML.
        2. 'Lê' (simula descriptografia interna se necessário).
        3. Retorna XML de resposta.
        """
        try:
            root = ET.fromstring(xml_string)
            
            # Cenário: Cadastro (POST)
            if root.tag == 'CadastroCliente':
                # O legado recebe o CPF criptografado, aqui simulamos que ele sabe ler
                cpf_encrypted = root.find('cpf').text
                # Apenas para log/debug (simulando processamento interno)
                print(f"[LEGADO] Recebido cadastro. CPF Encriptado: {cpf_encrypted}")
                
                # Resposta do Legado
                return f"""<RespostaCadastro><status>Sucesso</status><id>999</id><mensagem>Cliente processado no legado.</mensagem></RespostaCadastro>"""

            # Cenário: Consulta (GET)
            elif root.tag == 'ConsultaCliente':
                id_cliente = root.find('id').text
                print(f"[LEGADO] Consulta solicitada para ID: {id_cliente}")
                
                # O legado busca os dados e devolve o CPF criptografado para segurança
                # Simula dados do banco
                cpf_real = "123.456.789-00"
                cpf_cipher = encrypt_data(cpf_real)
                
                return f"""<RespostaConsulta><id>{id_cliente}</id><nome>Fulano de Tal</nome><email>fulano@teste.com</email><cpf_secreto>{cpf_cipher}</cpf_secreto></RespostaConsulta>"""
                
        except Exception as e:
            return f"<Erro>Falha no processamento legado: {str(e)}</Erro>"