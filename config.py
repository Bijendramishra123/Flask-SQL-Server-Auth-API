class Config:
    SECRET_KEY = 'your-secret-key-here-change-in-production'
    JWT_SECRET_KEY = 'your-jwt-secret-key-change-in-production'
    
    # SQL Server Connection String with your details
    SQLALCHEMY_DATABASE_URI = 'mssql+pyodbc://@LAPTOP-I1G6P5GL\\SQLEXPRESS/LoginDB?trusted_connection=yes&driver=ODBC+Driver+17+for+SQL+Server'
    SQLALCHEMY_TRACK_MODIFICATIONS = False