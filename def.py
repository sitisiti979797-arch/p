def car(brand , model , year = ''):
    #
    if year:
        car_model = brand + " " + model + " " + year
    else:
        car_model = brand + " " + model

    return car_model

c_1 = car('bmw' , '730i' , 2020)
print(c_1)
c_2 = car('benz' , 'cls')
print(c_2)


def book_info(title , author):
    #
    print(f"The book {title} is written by {author}")

book_info(title="python" , author="Eric matthes")


def get_name(first_name , last_name):
    #
    full_name = first_name + " " + last_name
    return full_name.title()

while True:
    print("\n please tell me our name: ")
    f_name = input("first name: ")
    if f_name == 'q':
        break
    l_name = input("last name: ")
    if l_name == 'q':
        break
    print(f"hello {f_name} {l_name}!")
