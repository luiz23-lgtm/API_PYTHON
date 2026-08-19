from flask import Flask, jsonify, request

app = Flask(__name__)


livros = [
    {
        'id': 1,
        'titulo': 'O Senhor dos Anéis - A Sociedade do Anel',
        'autor': 'J.R.R. Tolkein'
    },
    {
        'id': 2,
        'titulo': 'O Senhor dos Anéis - As Duas Torres',
        'autor': 'J.R.R. Tolkein'
    },
    {
        'id': 3,
        'titulo': 'Hábitos Atômicos',
        'autor': 'James Clear'
    },
    {
        'id': 4,
        'titulo': 'O Senhor dos Anéis - O Retorno do Rei',
        'autor': 'J.R.R. Tolkein'
    },
    {
        'id': 5,
        'titulo': 'Clean Code',
        'autor': 'Robert C. Martin'
    },
    {
        'id': 6,
        'titulo': 'O Poder do Hábito',
        'autor': 'Charles Duhigg'
    },
    {
        'id': 7,
        'titulo': 'Duna',
        'autor': 'Frank Herbert'
    },
    {
        'id': 8,
        'titulo': 'Mindset',
        'autor': 'Carol S. Dweck'
    },
    {
        'id': 9,
        'titulo': '1984',
        'autor': 'George Orwell'
    },
    {
        'id': 10,
        'titulo': 'A Revolução dos Bichos',
        'autor': 'George Orwell'
    }
]

@app.route('/livros', methods=['GET'])
def obter_livros():
    return jsonify(livros)

@app.route('/livros/<int:id>', methods=['GET'])
def obter_livro_por_id(id):
    for livro in livros:
        if livro.get('id') == id:
            return jsonify(livro)
    return jsonify({'mensagem': 'Livro não encontrado'}), 404

@app.route('/livros/<int:id>', methods=['PUT'])
def editar_livro_por_id(id):
    livro_alterado = request.get_json()
    for indice, livro in enumerate(livros):
        if livro.get('id') == id:
            livros[indice].update(livro_alterado)
            return jsonify(livros[indice])
    return jsonify({'mensagem': 'Livro não encontrado'}), 404

@app.route('/livros', methods=['POST'])
def criar_livro():
    dados = request.get_json()

    if not dados or 'titulo' not in dados or 'autor' not in dados:
        return jsonify({'mensagem': 'É necessário informar "titulo" e "autor"'}), 400

    novo_id = max((livro['id'] for livro in livros), default=0) + 1

    novo_livro = {
        'id': novo_id,
        'titulo': dados['titulo'],
        'autor': dados['autor']
    }

    livros.append(novo_livro)
    return jsonify(novo_livro), 201

@app.route('/livros/<int:id>', methods=['DELETE'])
def excluir_livro_por_id(id):
    for indice, livro in enumerate(livros):
        if livro.get('id') == id:
            livro_removido = livros.pop(indice)
            return jsonify({'mensagem': 'Livro excluído com sucesso', 'livro': livro_removido})
    return jsonify({'mensagem': 'Livro não encontrado'}), 404


if __name__ == '__main__':
    app.run(port=5000, host='localhost', debug=True)