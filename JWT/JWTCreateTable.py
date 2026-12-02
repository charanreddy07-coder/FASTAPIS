from JWTdatabase import BASE,Engine
import JWTtable

BASE.metadata.create_all(bind=Engine)
