from flask import Flask, render_template, request, redirect, url_for, flash
from models import Database, ProjectModel
from services import ReportService

app = Flask(__name__)
app.secret_key = "chave_super_secreta_para_flash_messages"

db = Database()
project_model = ProjectModel(db)

@app.route('/')
def index():
    search = request.args.get('search', '')
    projects = project_model.get_all(search)
    return render_template('index.html', projects=projects, search=search)

@app.route('/add', methods=['GET', 'POST'])
def add_project():
    if request.method == 'POST':
        title = request.form['title']
        client = request.form['client']
        value = request.form['value']
        status = request.form['status']
        
        try:
            project_model.create(title, client, value, status)
            flash('Projeto adicionado com sucesso!', 'success')
            return redirect(url_for('index'))
        except ValueError as e:
            flash(str(e), 'danger')
            
    return render_template('form.html', project=None)

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_project(id):
    project = project_model.get_by_id(id)
    if not project:
        flash('Projeto não encontrado.', 'danger')
        return redirect(url_for('index'))

    if request.method == 'POST':
        try:
            project_model.update(
                id,
                request.form['title'],
                request.form['client'],
                request.form['value'],
                request.form['status']
            )
            flash('Projeto atualizado com sucesso!', 'success')
            return redirect(url_for('index'))
        except Exception as e:
            flash(f"Erro ao atualizar: {e}", 'danger')

    return render_template('form.html', project=project)

@app.route('/delete/<int:id>')
def delete_project(id):
    project_model.delete(id)
    flash('Projeto excluído.', 'info')
    return redirect(url_for('index'))

@app.route('/export')
def export_report():
    try:
        projects = project_model.get_all()
        filepath = ReportService.export_to_json(projects)
        flash(f'Relatório gerado com sucesso em: {filepath}', 'success')
    except Exception as e:
        flash(str(e), 'danger')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)