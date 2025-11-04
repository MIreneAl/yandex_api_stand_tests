import configuration

import requests 

def get_user_table():
    return requests.get(configuration.URL_SERVICE + configuration.USERS_TABLE_PATH)

response = get_user_table()

print(response.status_code)