from flask import Flask, request, jsonify, render_template,redirect
from flask_cors import CORS
from werkzeug.utils import secure_filename
import os
from flask import session
import uuid
import json
from datetime import datetime
from dbconnect import *

import mysql.connector
from datetime import datetime
import os
import os
import hashlib
from datetime import datetime
import numpy as np
import random
import requests

from flask import Flask, request, jsonify, session
from flask_sqlalchemy import SQLAlchemy

import os
from dbconnect import inserquery, inserquerypara,recoredselect  # Assuming your dbconnect methods for MySQL
import MySQLdb
app = Flask(__name__)
app.config['SESSION_TYPE'] = 'memcached'
app.config['SECRET_KEY'] = 'super secret key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:@localhost/charity'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

CORS(app, resources={r"/*": {"origins": "*"}}) 

def calculate_priority(posts):
    new_posts = []

    for post in posts:
        post_id = post[0]
        title = post[1]
        description = post[2]

        donation_query = f"SELECT COUNT(*) FROM donateinfo WHERE Postid='{post_id}'"
        donation_count = recoredselect(donation_query)[0][0]

        need = len(description) % 5 + 1
        urgency = random.randint(1, 5)
        donation_factor = max(0, 5 - donation_count)

        priority = (need * 2) + urgency + donation_factor

        # 🔥 NEW LINE
        is_high = priority >= 10

        new_posts.append({
            "id": post_id,
            "title": title,
            "description": description,
            "priority": priority,
            "donations": donation_count,
            "high": is_high   # ✅ important
        })

    return new_posts

      

@app.route('/')
def hello():
    message= ''
    return render_template("index.html")

@app.route('/index')
def index():
    message= ''
    return render_template("index.html")

@app.route('/login')
def login():
    message= ''
    return render_template("login.html",message = message)

@app.route('/orphangeregister')
def orphangeregister():
    message= ''
    return render_template("orphangeregister.html",message = message)
@app.route('/orphangelogin')
def orphangelogin():
    message= ''
    return render_template("orphangelogin.html",message = message)


@app.route('/admin')
def admin():
    raw = recoredselect("SELECT id, title, postdetails, catagory, datetimeinfo FROM postinfo")
    posts = greedy_sort(calculate_priority(raw))
    print(posts)
    high_alerts = [p for p in posts if p["priority"] >= 5]
    print("HIGH ALERTS:", high_alerts)

    return render_template("admin.html", posts=posts, high_alerts=high_alerts)

@app.route('/addcata')
def addcata():
    
    dataQuery = "SELECT * FROM catagory"
    dataInfo = recoredselect(dataQuery)
    print(dataQuery)
    print(dataInfo)
    return render_template("addcata.html",  message=dataInfo)

@app.route('/addpost')
def addpost():
    orphange_id =str( session['id'])
    orphange_name =str( session['name'])
    dataQuery = "SELECT * FROM catagory"
    cata = recoredselect(dataQuery)
    dataQuery = "SELECT * FROM postinfo WHERE orphange_id='%s'" % (orphange_id) 
    message = recoredselect(dataQuery)
    return render_template("addpost.html",  cata=cata,message=message)

@app.route('/viewvoluteer')
def viewvoluteer():
    orphange_id_id =str( session['id'])
    dataQuery = '''
    SELECT 
    d.volunteerId AS userid,
    a.name,
    a.email,
    a.mno,
    d.Postid,
    p.title,
    p.postdetails AS post_description,
    d.description AS donate_description,
    d.datetimeinfo
FROM 
    donateinfo d
JOIN 
    postinfo p ON d.Postid = p.id and p.orphange_id='%s'
JOIN 
    ACCOUNT a ON d.volunteerId = a.id
    ''' % (orphange_id_id)

    message = recoredselect(dataQuery)
    

    return render_template("viewvoluteer.html", message=message)

@app.route('/fair_distribution')
def fair_distribution():
    dataQuery = "SELECT * FROM postinfo"
    posts = recoredselect(dataQuery)

    prioritized_posts = calculate_priority(posts)

    return render_template("fair_distribution.html", posts=prioritized_posts)

@app.route('/viewvoluteeradmin')
def viewvoluteeradmin():
    dataQuery = '''
    SELECT 
    d.volunteerId AS userid,
    a.name,
    a.email,
    a.mno,
    d.Postid,
    p.title,
    p.postdetails AS post_description,
    d.description AS donate_description,
    d.datetimeinfo
FROM 
    donateinfo d
JOIN 
    postinfo p ON d.Postid = p.id
JOIN 
    ACCOUNT a ON d.volunteerId = a.id
    '''

    message = recoredselect(dataQuery)
    

    return render_template("viewvoluteeradmin.html", message=message)


@app.route('/dashboard')
def dashboard():
      return render_template("dashboard.html",  name=session['name'])

@app.route('/viewpostdonate')
def viewpostdonate():
    dataQuery = "SELECT * FROM postinfo"
    message = recoredselect(dataQuery)
    return render_template("viewpostdonate.html",  message=message)

import json




@app.route('/get_charity_post/<id>')
def get_charity_post(id):
    print(id)

    sql = "SELECT orphange_id FROM postinfo WHERE id='%s'" % id
    orphange_id = recoredselect(sql)
    print(orphange_id)

    sql = "SELECT * FROM charity WHERE id='%s'" % orphange_id[0]
    data = recoredselect(sql)


    charity = {
        "name": data[0][1],
        "email": data[0][2],
        "mno": data[0][5],
        "license_number": data[0][6],
        "address": data[0][7],
        "status": data[0][11]
    }

    return json.dumps(charity)



@app.route('/get_charity/<id>')
def get_charity(id):

    sql = "SELECT * FROM charity WHERE id='%s'" % id
    data = recoredselect(sql)

    charity = {
        "name": data[0][1],
        "email": data[0][2],
        "mno": data[0][5],
        "license_number": data[0][6],
        "address": data[0][7],
        "status": data[0][11]
    }

    return json.dumps(charity)

@app.route('/viewdonatedata')
def viewdonatedata():
    
    volunteer_id =str( session['id'])

    query = """
    SELECT 
        d.volunteerId AS userid,
        d.Postid,
        p.title,
        p.postdetails AS post_description,
        d.description AS donate_description,
        d.datetimeinfo
    FROM 
        donateinfo d
    JOIN 
        postinfo p ON d.Postid = p.id
    WHERE 
        d.volunteerId = %s;
    """
    print(volunteer_id)
    message = recoredselectpara(query,volunteer_id)
    return render_template("viewdonatedata.html",  message=message)

@app.route('/smart_view_posts')
def smart_view_posts():
    import random
    dataQuery = "SELECT title, postdetails, orphange_name FROM postinfo ORDER BY datetimeinfo DESC"
    posts_raw = recoredselect(dataQuery)
    posts = []
    for post in posts_raw:
        priority = round(random.uniform(1.0, 10.0), 2)  # Mock smart priority score
        posts.append({
            'title': post[0],
            'postdetails': post[1],
            'orphange_name': post[2],
            'priority': priority
        })
    return render_template("smart_view_posts.html", posts=posts)


@app.route('/register_Orphanage', methods=['POST'])
def register_Orphanage():
    name = request.form['Orphanage_name']
    email = request.form['email']
    username = request.form['username']
    password = request.form['password']
   
    phone = request.form['phone']
    license_number = request.form['license_number']
    address = request.form['address']
    num_children = request.form['num_children']
    age_group = request.form['age_group']

  
    certificate = request.files['certificate']
    filepath = ""
    if certificate:
        filepath = os.path.join("static/uploads", certificate.filename)
        certificate.save(filepath)
    check_license = '''SELECT * FROM charity WHERE license_number="%s"''' % (license_number)
    data_license = recoredselect(check_license)


    check_email = '''SELECT * FROM charity WHERE email="%s"''' % (email)
    data_email = recoredselect(check_email)


    check_username = '''SELECT * FROM charity WHERE username="%s"''' % (username)
    data_username = recoredselect(check_username)



    if data_license:
        message = "License Number already exists!"
        return render_template('orphangeregister.html', message=message)

    elif data_email:
        message = "Email already registered!"
        return render_template('orphangeregister.html', message=message)

    elif data_username:
        message = "Username already taken!"
        return render_template('orphangeregister.html', message=message)


    else:
        access_status="Inactive"
        sql1 = '''INSERT INTO charity(name,email,username,password,phone,license_number,address,certificate,num_children,age_group,access_status) 
            VALUES ("%s","%s","%s","%s","%s","%s","%s","%s","%s","%s","%s")''' % (
            name, email, username, password, phone, license_number, address, certificate.filename, num_children, age_group, access_status)
        inserquery(sql1)
        message = f"{email} Charity Registered Successfully"
        return render_template('orphangeregister.html', message=message)


@app.route('/register', methods=["POST"])
def register():
    if request.method == 'POST':
        email = request.form["volunteer-email"]
        password = request.form["volunteer-password"]
        username = request.form["volunteer-name"]
        message = request.form["volunteer-message"]
       
        mno = request.form["volunteer-mno"]
      
        sql1 = '''INSERT INTO account(name,email,  mno, password, description) 
                  VALUES ("%s", "%s", "%s", "%s", "%s")''' % (username, email, mno, password,message)
        inserquery(sql1)
        message = f"{email} account Created Successfully"
        

    return render_template('index.html', message=message)



@app.route('/addcatagory', methods=["POST"])
def addcatagory():
    if request.method == 'POST':
        name = request.form["cata-name"]
        message = request.form["cata-message"]
       
        sql1 = '''INSERT INTO catagory(name,description) 
                  VALUES ("%s", "%s")''' % (name, message)
        inserquery(sql1)
        message = f"{name} catagory Created Successfully"
        

    dataQuery = "SELECT * FROM catagory"
    dataInfo = recoredselect(dataQuery)
    print(dataQuery)
    print(dataInfo)
    return render_template("addcata.html",  message=dataInfo)

@app.route('/donatenow', methods=["POST"])
def donatenow():
    if request.method == 'POST':
        name = request.form["categoryIdInput"]
        message = request.form["cata-message"]
        now = datetime.now()
        formatted = now.strftime("%Y-%m-%d %H:%M:%S")
        userid=session['id']
       
        sql1 = '''INSERT INTO donateinfo(volunteerId,Postid,description,datetimeinfo) 
                  VALUES ("%s", "%s","%s", "%s")''' % (userid,name, message,formatted)
        inserquery(sql1)
        message = f"{name} catagory Created Successfully"
        

    dataQuery = "SELECT * FROM postinfo"
    message = recoredselect(dataQuery)
    return render_template("viewpostdonate.html",  message=message)


@app.route('/addpostdata', methods=["POST"])
def addpostdata():
    if request.method == 'POST':
        name = request.form["cata-name"]
        catatitle = request.form["cata-title"]
        
        message = request.form["cata-message"]
        orphange_id =str( session['id'])
        orphange_name =str( session['name'])
        now = datetime.now()
        formatted = now.strftime("%Y-%m-%d %H:%M:%S")
       
        sql1 = '''INSERT INTO postinfo(title,postdetails,catagory,datetimeinfo,orphange_id,orphange_name) 
                  VALUES ("%s","%s", "%s","%s", "%s","%s")''' % (catatitle,message, name,formatted,orphange_id,orphange_name)
        inserquery(sql1)
        message = f"{message} post Created Successfully"
        

    dataQuery = "SELECT * FROM catagory"
    cata = recoredselect(dataQuery)
    dataQuery = "SELECT * FROM postinfo WHERE orphange_id='%s'" % (orphange_id) 
    message = recoredselect(dataQuery)
    return render_template("addpost.html",  cata=cata,message=message)


@app.route('/authorised', methods=["POST"])
def authorised():
    print("LOGIN HIT")

    email = request.form["volunteer-email"]
    password = request.form["volunteer-password"]

    if email=="Admin@gmail.com" and password=="Admin":
        session['id'] = 1
        session['name'] = "Admin"
        return render_template('admin.html', name=session['name'])

    dataQuery = "SELECT * FROM account WHERE email='%s' AND password='%s'" % (email, password)
    dataInfo = recoredselect(dataQuery)

    if dataInfo:
        session['id'] = dataInfo[0][0]
        session['name'] = dataInfo[0][1]

        # 🔥 ADD THIS (STEP 6)
        high_alerts = [{"title": "Test Alert", "priority": 10}]

        return render_template(
            'dashboard.html',
            name=session['name'],
            high_alerts=high_alerts
        )

    else:
        return render_template('login.html', message="Invalid credentials")

@app.route('/view_charity')
def view_charity():
    sql = "SELECT * FROM charity"
    data = recoredselect(sql)

    return render_template('view_charity.html', data=data)

@app.route('/activate_charity/<id>')
def activate_charity(id):
    sql = "UPDATE account SET status='Active' WHERE id=%s"
    inserquerypara(sql, (id,))
    return redirect(url_for('view_charity'))


@app.route('/deactivate_charity/<id>')
def deactivate_charity(id):
    sql = "UPDATE account SET status='Inactive' WHERE id=%s"
    inserquerypara(sql, (id,))
    return redirect(url_for('view_charity'))

@app.route('/authorisedorphanage', methods=["POST"])
def authorisedorphanage():
    email = request.form["volunteer-email"]
    password = request.form["volunteer-password"]
    if email=="Admin@gmail.com" and password=="Admin":
        session['id'] = 1
        session['name'] = "Admin"
        return render_template('admin.html', name=session['name'])

    dataQuery = "SELECT * FROM charity WHERE email='%s' AND password='%s' and access_status='%s'" % (email, password,"Active")
    dataInfo = recoredselect(dataQuery)
    if dataInfo:
        session['id'] = dataInfo[0][0]
        session['name'] = dataInfo[0][1]
        
        return render_template('dashboardcharity.html', name=session['name'])
    else:
        return render_template('login.html', message="Account Not Activated")



if __name__ == '__main__':
    app.run(debug=True)

@app.route('/fix_db')
def fix_db():
    try:
        inserquery("ALTER TABLE account ADD COLUMN status VARCHAR(20) DEFAULT 'Inactive'")
    except Exception as e:
        print(e)

    inserquery("UPDATE account SET status='Active'")
    return "Database Fixed ✅"