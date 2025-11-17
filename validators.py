from flask import session,request
from functools import wraps
import jwt

def authValidator(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        token = session['user']
        
        if not token:
            return 'Auth failed please login'
        
        try:
            user = jwt.decode(token,'BALACHANDAR',algorithms='HS256')
            request.user = user
        except jwt.ExpiredSignatureError:
            return 'session expired'
        except jwt.InvalidTokenError:
            return 'token error' 
        
        return func(*args,**kwargs) 
    return wrapper   