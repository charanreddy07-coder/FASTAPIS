from sqlalchemy import create_engine
from sqlalchemy import URL
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base







MYSQL_Name="root"
MYSQL_Pass="Charanr@07"
MYSQL_host="localhost"
MYSQL_port=3306
MYSQL_database="fastapi"


Database_Url=URL.create(
    drivername="mysql+pymysql",
    username=MYSQL_Name,
    password=MYSQL_Pass,
    host=MYSQL_host,
    port=MYSQL_port,
    database=MYSQL_database
)


Engine=create_engine(Database_Url)


Session=sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=Engine
)


def get_db():
    D=Session()

    try:
        yield D

    finally:
        D.close()



BASE=declarative_base()
