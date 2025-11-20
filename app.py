from flask import Flask,request,redirect,url_for,render_template,make_response
from datetime import datetime
app=Flask(__name__)
userdata={}
statements={}
@app.route('/')
def home():
    return render_template('welcome.html')

@app.route('/register',methods=['GET','POST'])
def register():
    if request.method=='POST':
        username=request.form.get('uname')
        userpassword=request.form.get('upassword')
        useremail=request.form.get('uemail')
        userpin=request.form.get('upin')

        if username not in userdata:
            userdata[username]={'password':userpassword,'email':useremail,'pin_num':userpin,'Amount':0}
            if username not in statements:
                statements[username]={'deposit_statement':[],'withdraw_statement':[]}
            return redirect(url_for('login'))
        else:
            return 'Username already Existed'

    return render_template('register.html')

@app.route('/login',methods=['GET','POST'])
def login():
    if request.method=='POST':
        log_uname=request.form.get('uname')  #ankitha
        log_password=request.form.get('upassword') #ank@87
        log_pin=request.form.get('upin')  #1234
        if log_uname in userdata:
            if userdata[log_uname]['password']==log_password:
                if userdata[log_uname]['pin_num']==log_pin:
                    resp=make_response(redirect(url_for('dashboard')))
                    resp.set_cookie('userdata',log_uname)
                    return resp
                else:
                    return 'pin is Wrong'
            else:
                return 'password is Wrong'
        else:
            return 'Username doesnt exist!!'
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    if request.cookies.get('userdata'):
        username=request.cookies.get('userdata')
        return render_template('dashboard.html',user_name=username)
    else:
        return 'Please Login!!'
    

@app.route('/deposit',methods=["GET","POST"])
def deposit():
    if request.cookies.get('userdata'):
        if request.method=='POST':
            username=request.cookies.get('userdata')
            deposit_amount=int(request.form.get('amount'))
            if deposit_amount>0:
                if deposit_amount<=50000:
                    if deposit_amount%100==0:
                        userdata[username]['Amount']+=deposit_amount
                        deposit_time=datetime.now()
                        deposit_data=(deposit_amount,deposit_time)
                        statements[username]['deposit_statement'].append(deposit_data)
                        return redirect(url_for('balance'))
                    else:
                        return f'{deposit_amount} is not a multiple of 100'
                else:
                    return 'Amount must be less than ₹50,000'
            else:
                return 'Amount must be greater than ₹0'
        
        return render_template('deposit.html')
    else:
        return redirect(url_for('login'))
    

@app.route('/withdraw',methods=['GET','POST'])
def withdraw():
    if request.cookies.get('userdata'):
        if request.method=='POST':
            username=request.cookies.get('userdata')
            balance_amount=userdata[username]['Amount']
            withdraw_amount=int(request.form.get('amount'))
            if withdraw_amount<=balance_amount:
                if withdraw_amount>0 and withdraw_amount<=50000:
                        if withdraw_amount%100==0:
                            userdata[username]['Amount']-=withdraw_amount
                            withdraw_time=datetime.now()
                            withdraw_data=(withdraw_amount,withdraw_time)
                            statements[username]['withdraw_statement'].append(withdraw_data)
                            return redirect(url_for('balance'))
                        else:
                            return f'{withdraw_amount} is not a multiple of 100'
                else:
                    return f'Amount must be between ₹0 and ₹500,000'
            else:
                return f'Insufficient balance!!'
        
        return render_template('withdraw.html')
    else:
        return redirect(url_for('login'))


@app.route('/balance')
def balance():
    if request.cookies.get('userdata'):
        username=request.cookies.get('userdata')
        stored_balance=userdata[username]['Amount']
        return render_template('balance.html',final_balance=stored_balance)
    else:
        return redirect(url_for('login'))
    
@app.route('/new')
def new():
    name='Ankitha'
    age=22
    return render_template('new.html',name=name,age=age)

@app.route('/user_statements')
def user_statements():
    if request.cookies.get('userdata'):
        username=request.cookies.get('userdata')
        deposit_stat_data=statements[username]['deposit_statement']
        withdraw_stat_data=statements[username]['withdraw_statement']
        return render_template('statements.html',deposit_stat=deposit_stat_data,withdraw_stat=withdraw_stat_data)
    else:
        return redirect(url_for('login'))
    
@app.route('/logout')
def logout():
    if request.cookies.get('userdata'):
        username=request.cookies.get('userdata')
        resp=make_response(redirect(url_for('home')))
        resp.delete_cookie('userdata')
        return resp
    else:
        return redirect(url_for('register'))

@app.route('/delete_acc')
def delete_acc():
    if request.cookies.get('userdata'):
        username=request.cookies.get('userdata') 
        userdata.pop(username)
        resp=make_response(redirect(url_for('home')))
        resp.delete_cookie('userdata')
        return resp
    else:
        return redirect(url_for('login'))

app.run(use_reloader=True,debug=True)
