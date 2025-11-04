import data

import sender_stand_p1_request

def get_user_body(first_name):
    current_body = data.user_body.copy()
    current_body["firstName"] = first_name
    return current_body

def positive_assert(first_name):
     # В переменную user_body сохраняется обновлённое тело запроса
    user_body = get_user_body(first_name)
     # В переменную user_response сохраняется результат запроса на создание пользователя:
    user_response = sender_stand_p1_request.post_new_user(user_body)

    assert user_response.status_code == 201
    assert user_response.json()["authToken"] != "" 

    users_table_response = sender_stand_p1_request.get_users_table()
    str_user = user_body["firstName"] + "," + user_body["phone"] + "," \
           + user_body["address"] + ",,," + user_response.json()["authToken"] 
    print("Сформированная строка для поиска:", str_user)
    
    assert users_table_response.text.count(str_user) == 1 
    print(f"Тест для имени '{first_name}' пройден успешно! Пользователь создан и найден в таблице.")
   
# Тест 1. Успешное создание пользователя
# Параметр fisrtName состоит из 2 символов
def test_create_user_2_letter_in_first_name_get_success_response():
   positive_assert("Aa") 
    
    # Тест 2. Успешное создание пользователя
# Параметр fisrtName состоит из 15 символов
def test_create_user_15_letter_in_first_name_get_success_response():
    positive_assert("Ааааааааааааааа") 
    
  # Тест 5. Успешное создание пользователя
# Параметр fisrtName состоит из английский букв
def test_create_user_english_letter_in_first_name_get_success_response():
   positive_assert("QWErty")    

  # Тест 6. Успешное создание пользователя
# Параметр fisrtName состоит из русский букв
def test_create_user_russian_letter_in_first_name_get_success_response():
    positive_assert("Мария") 

if __name__ == "__main__":
        test_create_user_2_letter_in_first_name_get_success_response()
        test_create_user_15_letter_in_first_name_get_success_response()
        test_create_user_english_letter_in_first_name_get_success_response()
        test_create_user_russian_letter_in_first_name_get_success_response()