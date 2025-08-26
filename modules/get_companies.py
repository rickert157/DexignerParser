from bs4 import BeautifulSoup

from SinCity.colors import RED, RESET, GREEN, BLUE
from SinCity.Agent.header import header

from modules.config import (
        file_sub, 
        result_path_file, 
        result_dir,
        complite_doc
        )
from modules.miniTools import parserDirs

import requests, os, csv, sys, time

def ListSub():
    list_categories = []
    with open(file_sub, 'r') as file:
        for row in csv.DictReader(file):
            category = row['Category']
            link = row['Link']

            data = {'category':category, 'link':link}
            list_categories.append(data)
    return list_categories

def parserCompanies(body:str, category:str):
    block = body.find('article')
    
    number_company = 0
    
    for company in block.find_all(class_='item'):
        number_company+=1

        try:name = company.find('h3').text
        except:name = None

        try:description = company.find(class_='listing-description').text
        except:description = None
        
        try:domain = company.find(class_='url').text
        except:domain = None

        try:location = company.find(class_='location').text
        except:location = None

        print(
                f'<- {number_company} -> {BLUE}{name}\n'
                f'Description: {description}\n'
                f'Domain: {domain}\n'
                f'Location: {location}{RESET}\n'
                f'Category: {category}\n'
                )
        if domain != None:
            RecordingCompany(
                    company=name, 
                    domain=domain,
                    category=category,
                    description=description, 
                    location=location
                    )

def RecordingCompany(
        company:str, 
        domain:str, 
        description:str, 
        location:str, 
        category:str
        ):
    if not os.path.exists(result_dir):os.makedirs(result_dir)
    if not os.path.exists(result_path_file):
        with open(result_path_file, 'a') as file:
            write = csv.writer(file)
            write.writerow(['Company', 'Domain', 'Category', 'Description', 'Location'])

    with open(result_path_file, 'a+') as file:
        write = csv.writer(file)
        write.writerow([company, domain, category, description, location])


def getCountPages(body:str):
    try:
        navdiv = body.find(id='navdiv')
        ol = navdiv.find('ol')
        count_li = []
        for li in ol.find_all('li'):
            count_li.append(li.get_text())
        return len(count_li)-1
    except Exception as err:
        if 'NoneType' not in str(err):
            print(err)
        return 1

def getCompanies(url_test:str=None):
    list_categories = ListSub()
    
    number_category = 0
    for data in list_categories:
        number_category+=1
        category = data['category']
        link = data['link']

        complite_list_link = CompliteLink()
        if link not in complite_list_link:
            print(
                    f'[{RED}{number_category}{RESET}/{GREEN}'
                    f'{len(list_categories)}{RESET}]'
                    f'Category: {category}\n'
                    f'{link}\n'
                    )
            body = parserDirs(url=link)
            count_page = getCountPages(body=body)
            print(f'count page: {count_page}')
            time.sleep(1)

            parserCompanies(body=body, category=category)
        
            if count_page != 1:
                for number_page in range(2, count_page+1):
                    new_page = f'{link}/{number_page}'

                    body = parserDirs(url=new_page)
                    parserCompanies(body=body, category=category)
                    time.sleep(1)
        
            RecordingComplite(url=link)

def CompliteLink():
    list_url = []
    if os.path.exists(complite_doc):
        with open(complite_doc, 'r') as file:
            for line in file.readlines():
                url = line.strip()
                list_url.append(url)
    
    return list_url

def RecordingComplite(url:str):
    with open(complite_doc, 'a+') as file:
        file.write(f'{url}\n')

