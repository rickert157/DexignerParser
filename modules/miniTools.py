from modules.config import data_dir
import os

def initParser():
    if not os.path.exists(data_dir):os.makedirs(data_dir)

