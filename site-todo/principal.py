from flask import Flask, render_template, url_for, request, redirect
from models import Tarefa, listar, criarTarefa, listar_concluidas, concluiTarefa, apagaTarefa, atualizaTarefa
from banco import Banco
import ast

app = Flask(__name__)
app.secret_key = 'samuel'

db = Banco(
    host="localhost",
    user="macbook",
    password="admin",
    db="todolist",
    port=5432
)


@app.route('/', methods=["GET", "POST"])
def index():
    tarefas = listar()
    return render_template('index.html', tarefas=tarefas)

@app.route('/novatarefa')
def novaTarefa():
    return render_template('novatarefa.html')

@app.route('/criar', methods=["POST"])
def criarTarefaView():
    titulo = request.form['titulo']
    descricao = request.form['descricao']
    data = request.form['data']
    tarefa = Tarefa(titulo, descricao, data)
    criarTarefa(tarefa)
    return redirect(url_for('index'))

@app.route('/editar', methods=["POST"])
def editarTarefaView():
    titulo = request.form['titulo']
    descricao = request.form['descricao']
    data = request.form['data']
    atualizaTarefa(titulo, descricao, data, request.form.get('bt_editatarefa'))
    return redirect(url_for('index'))

@app.route('/tarefa_acao', methods=["POST"])
def tarefa_acao():
    if request.form.get('bt_concluitarefa'):
        return tarefaConcluida()
    elif request.form.get('bt_apagatarefa'):
        return apagaTarefaBotao()
    elif request.form.get('bt_editatarefa'):
        dado = request.form["bt_editatarefa"]
        tarefa = ast.literal_eval(dado)
        return render_template('editaTarefa.html', tarefa=tarefa)
    else:
        pass
    
def tarefaConcluida():
    dado = request.form["bt_concluitarefa"]
    tarefa_conclui = ast.literal_eval(dado)
    concluiTarefa(tarefa_conclui)
    # concluiTarefa(tarefa_conclui)
    return redirect(url_for('index'))

@app.route('/filtrar', methods=["POST"])
def filtrar():
    filtro = request.form.get('filtro')

    if filtro == "concluidas":
        tarefas = listar_concluidas()
    elif filtro == "nao_concluidas":
        tarefas = [t for t in listar() if not t["feito"]]
    else:
        tarefas = listar()
    return render_template('index.html', tarefas=tarefas)

@app.route('/apagaTarefa', methods=["POST"])
def apagaTarefaBotao():
    dado = request.form["bt_apagatarefa"]
    tarefa = ast.literal_eval(dado)
    apagaTarefa(tarefa)
    return redirect(url_for('index'))

app.run(debug=True)