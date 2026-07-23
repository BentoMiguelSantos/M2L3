from flask import Flask
import random
import secrets
app = Flask(__name__)
fatos_interessantes = [
"A maioria das pessoas que sofre de dependência tecnológica sente um forte estresse quando fica fora da área de cobertura de rede ou não pode usar seus dispositivos",
"De acordo com um estudo realizado em 2018, mais de 50% das pessoas entre 18 e 34 anos se consideram dependentes de seus smartphones.",
"O estudo da dependência tecnológica é uma das áreas mais relevantes da pesquisa científica moderna",
"Segundo um estudo de 2019, mais de 60% das pessoas respondem a mensagens de trabalho em seus smartphones dentro de 15 minutos após sair do trabalho",
"Uma forma de combater a dependência tecnológica é buscar atividades que tragam prazer e melhorem o humor",
"Elon Musk afirma que as redes sociais são projetadas para nos manter dentro da plataforma, fazendo com que passemos o máximo de tempo possível consumindo conteúdo",
"Elon Musk também defende a regulamentação das redes sociais e a proteção dos dados pessoais dos usuários. Ele afirma que as redes sociais coletam uma enorme quantidade de informações sobre nós, que podem ser usadas para manipular nossos pensamentos e comportamentos",
"As redes sociais têm pontos positivos e negativos, e devemos estar atentos a ambos ao utilizar essas plataformas"
]
@app.route("/")
def hello_world():
    return ('<h1>Hello, World!</h1>'
            '<a href="/fatos">Veja um fato aleatório!</a> '
            )

@app.route('/fatos')
def fatos():
    return (f'<p>{random.choice(fatos_interessantes)}</p>'
                '<a href="/secret">SECRETO</a>')
                                           

@app.route('/secret')
def secret():
    senha = secrets.token_urlsafe(8)
    return (f'Sua senha secreta é {senha}<br><br>'
            '<a href="/">Qlique aqui para voltar à página inicial</a>'
    )

app.run(debug=True)
