class Config:
    SECRET_KEY = "4a293bc3d4e7b97957e65bd41c276e92"  # sua chave hex
    SQLALCHEMY_DATABASE_URI = "sqlite:///dosagem.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    DEBUG = True



CONVERSAO_MASSA_PARA_MG = {'g': 1000, 'mg': 1, 'mcg': 0.001}
CONVERSAO_VOLUME_PARA_ML = {'l': 1000, 'ml': 1}