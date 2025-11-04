import configuration

import requests 

import data

def post_new_user(body):
      return requests.post(configuration.URL_SERVICE + configuration.CREATE_USER_PATH,
                         json=body,
                         headers=data.headers)
if __name__ == "__main__": #добавила
  response = post_new_user(data.user_body)
  print(response.status_code)
  print(response.json())

def get_users_table():
    return requests.get(configuration.URL_SERVICE + configuration.USERS_TABLE_PATH)