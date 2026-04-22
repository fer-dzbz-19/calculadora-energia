from flask import Flask,render_template, request

app = Flask(__name__)

def result_calculate(size, lights, device):
    home_coef = 100
    light_coef = 0.04
    devices_coef = 5   
    return size * home_coef + lights * light_coef + device * devices_coef 

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/<int:size>')
def lights(size):
    return render_template('lights.html', size=size)

@app.route('/<int:size>/<int:lights>')
def electronics(size, lights):
    return render_template('electronics.html', size=size, lights=lights)

@app.route('/<int:size>/<int:lights>/<int:device>')
def end(size, lights, device):
    return render_template(
        'end.html', 
        result=result_calculate(size, lights, device)
    )

@app.route('/form')
def form():
    return render_template('form.html')

@app.route('/submit', methods=['POST'])
def submit_form():
    name = request.form.get('name')
    email = request.form.get('email')
    address = request.form.get('address')
    date = request.form.get('date')

    # Validação simples
    if not name or not email:
        return "Erro: Nome e email são obrigatórios"

    # Salvar no arquivo
    with open('form.txt', 'a', encoding='utf-8') as f:
        f.write(f'Nome: {name}\n')
        f.write(f'Email: {email}\n')
        f.write(f'Endereço: {address}\n')
        f.write(f'Data: {date}\n')
        f.write('------------------------\n')

    return render_template('form_result.html', 
                           name=name,
                           email=email,
                           address=address,
                           date=date)

if __name__ == '__main__':
    app.run(debug=True)