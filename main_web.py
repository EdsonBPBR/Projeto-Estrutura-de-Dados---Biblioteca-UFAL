from flask import Flask

app = Flask(__name__, static_folder='static')
app.secret_key="Estrutura_de_Dados2026.1"

from views import *

if __name__ == '__main__':
    app.run(debug=True)