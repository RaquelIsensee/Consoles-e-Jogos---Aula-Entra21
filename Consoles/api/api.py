from conexao import conexao
from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/consoles", methods=["GET"])
def consoles():
    with conexao.cursor() as cursor:
        sql = 'select * from consoles;'
        cursor.execute(sql)
        resultado = cursor.fetchall()
    return jsonify(resultado)

@app.route("/cadastrar/console", methods=["POST"])
def cadastrar_consoles():
    with conexao.cursor() as cursor:
        sql = 'INSERT INTO consoles (nomeConsole, fabricante, anoLancamento) values (%s, %s, %s)'
        valores = ( request.form['nomeConsole'], request.form["fabricante"], request.form['anoLancamento'])
        try:
            cursor.execute(sql, valores)
            conexao.commit()
            return jsonify({'mensagem': 'Cadastrado com sucesso'}), 201
        except Exception as e:
            print(e)
            return jsonify({'mensagem':'Erro ao cadastrar'}), 400

if __name__ == "__main__":
    app.run(debug=True)
