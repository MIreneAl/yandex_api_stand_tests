import data

import sender_stand_p1_request

# эта функция меняет значения в параметре firstName
def get_user_body(first_name):
    # копирование словаря с телом запроса из файла data, чтобы не потерять данные в исходном словаре
    current_body = data.user_body.copy()
    # изменение значения в поле firstName
    current_body["firstName"] = first_name
    # возвращается новый словарь с нужным значением firstName
    return current_body 

def test_create_user_2_letter_in_first_name_get_success_response():
    user_body = get_user_body("Аа")
    user_response = sender_stand_p1_request.post_new_user(user_body)
    assert user_response.status_code == 201
    assert user_response.json()["authToken"] != "" 
    users_table_response = sender_stand_p1_request.get_users_table()
    str_user = user_body["firstName"] + "," + user_body["phone"] + "," \
           + user_body["address"] + ",,," + user_response.json()["authToken"] 
    print("Строка для поиска в таблице:", str_user)
    assert users_table_response.text.count(str_user) == 1 
    print("Количество найденных совпадений:", users_table_response.text.count(str_user))