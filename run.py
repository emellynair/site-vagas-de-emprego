from flask import Flask, render_template, request, redirect, url_for, session
import mysql.connector

app = Flask(__name__)
app.secret_key = "chave_secreta_adm"  

# Função de conexão com o banco
def conexao_banco():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Emmy@082010",
        database="empregosoiapoque"
    )

# Página inicial
@app.route('/')
def index():
    conexao = conexao_banco()
    cursor = conexao.cursor(dictionary=True)
    cursor.execute("SELECT * FROM vagas ORDER BY id DESC")
    vagas = cursor.fetchall()
    conexao.close()
    return render_template('index.html', vagas=vagas)

# Login do administrador
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        usuario = request.form['usuario']
        senha = request.form['senha']

        # Dados fixos do administrador
        if usuario == 'admin' and senha == 'Emmy@082010': 
            session['admin'] = True
            return redirect(url_for('painel'))
        else:
            return render_template('login.html', erro="Usuário ou senha incorretos.")
    
    return render_template('login.html')

# Painel administrativo
@app.route('/painel')
def painel():
    if not session.get('admin'):
        return redirect(url_for('login'))
    
    conexao = conexao_banco()
    cursor = conexao.cursor(dictionary=True)
    cursor.execute("SELECT * FROM vagas ORDER BY id DESC")
    vagas = cursor.fetchall()
    conexao.close()
    return render_template('painel.html', vagas=vagas)

# Cadastrar vaga (somente admin)
@app.route('/cadastrar', methods=['GET', 'POST'])
def cadastrar_vaga():
    if not session.get('admin'):
        return redirect(url_for('login'))

    if request.method == 'POST':
        vaga = request.form['vaga']
        empresa = request.form['empresa']
        descricao = request.form['descricao']
        local = request.form['local']
        contato = request.form['contato']
        experiencia = request.form['experiencia']


        conexao = conexao_banco()
        cursor = conexao.cursor()
        cursor.execute("INSERT INTO vagas (vaga, empresa, descricao, local, contato, experiencia) VALUES (%s, %s, %s, %s, %s, %s)",
               (vaga, empresa, descricao, local, contato, experiencia))
        conexao.commit()
        conexao.close()
        return redirect(url_for('painel'))
    
    return render_template('cadastrar_vaga.html')

@app.route('/sobre')
def sobre():
    return render_template('sobre.html')

@app.route('/contato')
def contato():
    return render_template('contato.html')


# Excluir vaga
@app.route('/excluir/<int:id>')
def excluir_vaga(id):
    if not session.get('admin'):
        return redirect(url_for('login'))

    conexao = conexao_banco()
    cursor = conexao.cursor()
    cursor.execute("DELETE FROM vagas WHERE id = %s", (id,))
    conexao.commit()
    conexao.close()
    return redirect(url_for('painel'))

# Logout
@app.route('/logout')
def logout():
    session.pop('admin', None)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
