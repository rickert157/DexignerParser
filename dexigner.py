# парсер сервиса dexigner.com
from modules.get_companies import getCompanies

if __name__ == '__main__':
    try:
        getCompanies()
    except KeyboardInterrupt:
        print('\nExit...')
    except Exception as err:
        print(err)
