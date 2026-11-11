from Database import base,Engine
import model


base.metadata.create_all(bind=Engine)