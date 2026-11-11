from sqlalchemy import create_engine
from sqlalchemy import URL
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base







MYSQL_Name="root"
MYSQL_Pass="Charanr@07"
MYSQL_host="localhost"
MYSQL_port=3306
MYSQL_database="fastapi"


DATBASE_URL=URL.create(
    drivername="mysql+pymysql",
    username=MYSQL_Name,
    password=MYSQL_Pass,
    host=MYSQL_host,
    port=MYSQL_port,
    database=MYSQL_database
)


#Engine creation or start

Engine=create_engine(DATBASE_URL)


# Session 

Session=sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=Engine)


def get_bd():
    db=Session()

    try:
        yield db

    finally:
        db.close()



# base

base=declarative_base()


