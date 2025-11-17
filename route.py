from flask import Flask,render_template,request,redirect, session
from controller.authentication import Authentication
from validators import authValidator


app = Flask(__name__)
app.secret_key = "super_secret_123" 

@app.route('/')
def home():
    if session.get('user',False):
        return redirect('/dashboard')
    return render_template('index.html')

@app.route('/nav_login')
@app.route('/nav_register')

def reg_or_log():
    
    if session.get('user',False):
        return redirect('/dashboard')
    return render_template('login_and_register.html')

@app.route('/login',methods=['POST'])
@app.route('/register', methods = ['POST'])
def login():
    return Authentication().login() if request.path == '/login' else Authentication().register()

@app.route('/dashboard')
@authValidator
def dash():
    return render_template('dashboard.html')


@app.route('/email_check',methods = ['POST'])

def emailCheck():
    return Authentication().email_check()

if __name__ == "__main__":
    app.run(debug=True)