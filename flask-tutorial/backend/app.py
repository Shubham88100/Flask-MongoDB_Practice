from flask import Flask , request #jsonify
from dotenv import load_dotenv 
import os
import pymongo


load_dotenv()

MONGO_URI=os.getenv('MONGO_URI')

client=pymongo.MongoClient(MONGO_URI)
db=client.test
collection = db['flask-tutorial']

app=Flask(__name__)

@app.route('/submit',methods=['POST'])
def submit():
        form_data=dict(request.json)
        collection.insert_one(form_data)
        return 'Data submitted successfully!'

# @app.route('/view')
# def view():
#     data=collection.find()
    
#     data=list(data)
    
#     for item in data:
#         print(data)
        
#         del item['_id']
        
#     data={
            
#         'data':data
#         }
        
#     return jsonify(data)
    
# @app.route('/')
# def home():
#     #return 'Hello Users , Welcome to Home page'
#     day_of_week=datetime.today().strftime('%A')
#     current_time=datetime.now().strftime('%H:%M:%S')
#     return render_template('index.html',day_of_week=day_of_week,current_time=current_time)

# @app.route('/time')
# def time():
#     current_time=datetime.now().strftime('%H:%M')
#     return current_time

# @app.route('/api/<name>')
# def name(name):
#     return('Hello '+ name)

# @app.route('/add/<a>/<b>')
# def add(a,b):
#     sum=int(a)+int(b)
#     result={
#         'addition':sum
#     }
#     return result

# @app.route('/api')
# def name_age():
#     name=request.values.get('name')
#     age=int(request.values.get('age'))
#     result={
#         'name':name,
#         'age':age
#     }
#     return result
    
#     # #if age > 18:
#     #     return('Hello '+ name +', welcome to this site')
        
#     # else:
#     #     return("You are too young to use this site") 

if __name__ == '__main__':
    app.run(host='192.168.0.102',port=9000,debug=True)