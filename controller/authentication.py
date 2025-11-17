from model.config import Db
from flask import request,redirect,session
import jwt
import datetime



class Authentication:
    
    def login(self):
        
        data = request.form.to_dict()
      
        email = data['email']
        
        password = data['password']
        result = self.user_table.find_one({'email':email,'password':password})
        
        if result:
            result['_id'] = str(result['_id'])
            session['user'] = self.jwt_handle(result)
            print(session['user'])
            return redirect('/dashboard')
        
        return redirect('/nav_login?error=Invalid email or password')

        
    def register(self):
        
        data = request.form.to_dict()
    
        data['isAdmin'] = 0
        self.user_table.insert_one(data)
        data['_id'] = str(data['_id'])
        session['user'] = self.jwt_handle(data)
        return redirect('/dashboard')
    
    def email_check(self):
        data = request.get_json()
     
        email = data['email']
        
        result = self.user_table.find_one({'email':email})
        
        if result: return {'message':True}
        return {'message':False}
    
    def jwt_handle(self,datas):
        
        token = jwt.encode({'id':datas['_id'],'name':datas['name'],'email':datas['email'],'exp':datetime.datetime.utcnow()+datetime.timedelta(minutes=5)},'BALACHANDAR',algorithm="HS256")
        return token
        
    @property
    def user_table(self):
        return Db.db_connection('users')        