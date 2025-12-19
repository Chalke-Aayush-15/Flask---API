import mysql.connector

def getconnection() :
    return mysql.connector.connect(
        host = 'localhost',
        database = 'test',
        user = 'root',
        password = 'root',
        port = '3306'
    )

