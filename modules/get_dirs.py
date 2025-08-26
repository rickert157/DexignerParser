from bs4 import BeautifulSoup

from SinCity.colors import RED, RESET, GREEN
from SinCity.Agent.header import header

from modules.config import file_dirs, file_sub
from modules.miniTools import initParser

import requests, os, csv, sys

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

############################################
# первый этап парсинга - сбор категорий
############################################
def RecordingDirs(list_dirs:list, file_type:str, del_old:bool=True):
    if del_old == True:
        if os.path.exists(file_type):os.remove(file_type)
    
    if not os.path.exists(file_type):
        with open(file_type, 'a') as file:
            write = csv.writer(file)
            write.writerow(['Category', 'Link'])

    
    number_link=0
    if len(list_dirs) > 0:
        for obj in list_dirs:
            number_link+=1
            title = obj['title']
            link = obj['link']
            with open(file_type, 'a+') as file:
                write = csv.writer(file)
                write.writerow([title, link])
                print(f'[{number_link}] {GREEN}{title}{RESET}: {link}')
    

def getDirs(url:str=None, file_type:str=None, del_old:bool=True):
    if url == None:
        url = 'https://www.dexigner.com/directory/'
    if file_type == None:
        file_type = file_dirs
    elif file_type != None:
        file_type = file_sub

    resultParser = parserDirs(url=url)

    if False not in resultParser:
        list_link = []
        for link in resultParser.find_all('a'):
            try:
                title = link.text
                link = link.attrs['href']
                if '/directory/cat/' in link:
                    link = f'https://www.dexigner.com{link}'
                    data = {"title":title, "link":link}
                    list_link.append(data)
            except Exception as err:
                if 'href' not in str(err):
                    print(f'Error: {err}')
        
        RecordingDirs(list_dirs=list_link, file_type=file_type, del_old=del_old) 

############################################
# конец первого этапа - сбора категорий
############################################


############################################
#   второй этап - сбор подкатегорий 
############################################
def ListCat():
    list_categories = []
    with open(file_dirs, 'r') as file:
        for row in csv.DictReader(file):
            category = row['Category']
            link = row['Link']
            list_categories.append(link)

    return list_categories

def getSubcat():
    list_categories = ListCat()
    for url_category in list_categories:
        print(url_category)
        getDirs(url=url_category, file_type=file_sub, del_old=False)



############################################
# конец второго этапа - сбора подкатегорий 
############################################
if __name__ == '__main__':
    initParser()
    params = sys.argv
    if len(params) > 1:
        mode = params[1]
        try:
            if '--categories' in mode:
                getDirs(url=None, file_type=None)
            elif '--subcat' in mode:
                getSubcat()
            else:
                print(helper())
                sys.exit()
        except KeyboardInterrupt:
            print(f'{RED}\nExit...{RESET}')
    if len(params) == 1:
        print(helper())
        sys.exit()
