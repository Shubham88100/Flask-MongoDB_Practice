from flask import Flask, redirect , request ,render_template, url_for
# from datetime import datetime
import requests

BACKEND_URL = 'http://192.168.0.102:9000'

app=Flask(__name__)

@app.route('/')
def home():
    # #return 'Hello Users , Welcome to Home page'
    # day_of_week=datetime.today().strftime('%A')
    # current_time=datetime.now().strftime('%H:%M:%S')
    return render_template('index.html')

@app.route('/submit',methods=['POST'])
def submit():
    form_data=dict(request.form)
    requests.post(BACKEND_URL + '/submit' , json=form_data)
    if requests.status_codes==200:
        return redirect(url_for('success'))
    else:
        return render_template('index.html',error='Failed')
    
@app.route('/success')
def success():
    return 'Data submitted successfully!'

# @app.route('/get_data')
# def get_data():
#     response=requests.get(BACKEND_URL + '/view')
    
#     return response.json()
    
    
    
if __name__ == '__main__':
    app.run(host='192.168.0.102' ,port=8000, debug=True)