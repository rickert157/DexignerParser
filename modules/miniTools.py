from bs4 import BeautifulSoup

from SinCity.colors import RED, RESET, GREEN
from SinCity.Agent.header import header
from modules.config import data_dir

import os, requests

def initParser():
    if not os.path.exists(data_dir):os.makedirs(data_dir)

def helper():
    text = (
            f'{RED}Передай параметром режим{RESET}\n'
            f'--categories  Сбор основных категорий\n'
            f'--subcat      Сбор подкатегорий'
            )
    return text

def parserDirs(url:str):
    head = header()

    response = requests.get(url, headers=head)
    status = response.status_code
    if status == 200:
        bs = BeautifulSoup(response.text, 'lxml')
        return bs.body
    if status != 200:
        return f"Status code: {status}", False

