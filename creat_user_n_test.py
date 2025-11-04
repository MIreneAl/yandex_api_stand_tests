import data

import sender_stand_p1_request

def get_user_body(first_name):
    current_body = data.user_body.copy()
    print(f"Исходный user_body: {current_body}")  # ← ДОБАВЬТЕ
    current_body["firstName"] = first_name
    print(f"Обновленный user_body: {current_body}")  # ← ДОБАВЬТЕ
    return current_body

def negative_assert_symbol(first_name):
     # В переменную user_body сохраняется обновлённое тело запроса
    user_body = get_user_body(first_name)
     # В переменную user_response сохраняется результат запроса на создание пользователя:
    response = sender_stand_p1_request.post_new_user(user_body)

    print(f"Status Code: {response.status_code}")  # Добавьте это для отладки
    print(f"Response Body: {response.text}")      # И это

    assert response.status_code == 400

     # Проверка, что в теле ответа атрибут "code" равен 400
    assert response.json()["code"] == 400
    # Проверка текста в теле ответа в атрибуте "message"
    assert response.json()["message"] == "Имя пользователя введено некорректно. " \
                                             "Имя может содержать только русские или латинские буквы, " \
                                             "длина должна быть не менее 2 и не более 15 символов"
     
def negative_assert_no_first_name(user_body):
    response = sender_stand_p1_request.post_new_user(user_body)
    
    print(f"Status Code: {response.status_code}")
    print(f"Response Body: {response.text}")
    
    assert response.status_code == 400
    assert response.json()["code"] == 400
    assert response.json()["message"] == "Не все необходимые параметры были переданы" 

# Тест 3.
#Параметр fisrtName состоит из 1символа
def test_create_user_1_letter_in_first_name_get_error_response():
   print("Testing 1 symbol name...")  # Добавьте это
   negative_assert_symbol("А") 

# Тест 4.
# Параметр fisrtName состоит из 16 символа
def test_create_user_16_letter_in_first_name_get_error_response():
   print("Testing 16 symbol name...")  # Добавьте это
   negative_assert_symbol("Аааааааааааааааа") 
   
# Тест 7.
# Параметр fisrtName включает пробелы
#def test_create_user_has_space_letter_in_first_name_get_error_response():
 # print("Testing has space name...")  # Добавьте это
  #negative_assert_symbol("Человек и Ко")  
   
# Тест 8.
# Параметр fisrtName состоит из запрещенных спецсимвола
def test_create_user_special_symbol_in_first_name_get_error_response():
   print("Testing special symbol name...")  # Добавьте это
   negative_assert_symbol("№%@") 

   # Тест 9.
# Параметр fisrtName состоит из цифр
def test_create_user_has_number_in_first_name_get_error_response():
     print("Testing has number name...")  # Добавьте это
     negative_assert_symbol("123")  

      # Тест 10.
# В запросе нет параметра firstName
def test_create_user_no_first_name_get_error_response():
    # Копируется словарь с телом запроса из файла data в переменную user_body
    user_body = data.user_body.copy()
    # Удаление параметра firstName из запроса
    user_body.pop("firstName")
    print("Testing no first name...")  # Добавьте это
    # Проверка полученного ответа
    negative_assert_no_first_name(user_body)

     # Тест 11. Передана пустая строка.
# Параметр firstName состоит из пустой строки
def test_create_user_empty_first_name_get_error_response():
    user_body = get_user_body("")
    print("Testing empty first name...")  # Добавьте это
    # Проверка полученного ответа
    negative_assert_no_first_name(user_body) 

      # Тест 12.
# Параметр fisrtName состоит из другого типа параметра
def test_create_user_number_type_in_first_name_get_error_response():
    print("Testing number type name...")  # Добавьте это
    negative_assert_symbol(12) 

if __name__ == "__main__":
    test_create_user_1_letter_in_first_name_get_error_response()
    test_create_user_16_letter_in_first_name_get_error_response() 
    #test_create_user_has_space_letter_in_first_name_get_error_response() 
    test_create_user_special_symbol_in_first_name_get_error_response() 
    test_create_user_has_number_in_first_name_get_error_response()
    test_create_user_no_first_name_get_error_response()
    test_create_user_empty_first_name_get_error_response()
    test_create_user_number_type_in_first_name_get_error_response() 