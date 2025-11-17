from flask import Flask
from pymongo import MongoClient


class Db:
    
    @staticmethod
    def db_connection(tbl_name):
        try:
            
            py_client = MongoClient('mongodb://127.0.0.1:27017/')
            database = py_client['lap_shop']
            table = database[tbl_name]
            return table
        
        except:
            
            return 'Db connection failed'
        
       