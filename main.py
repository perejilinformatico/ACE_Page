from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def principal():
    return render_template('index.html')

@app.route('/objetivos')
def objetivos():
     return render_template('Objetivos.html')

@app.route('/faltas')
def faltas():
     return render_template('Faltas.html')

@app.route('/SyMP')
def SyMP():
     return render_template('/SyMP.html')

if __name__ == '__main__':
      app.run(host='0.0.0.0', port=5000)