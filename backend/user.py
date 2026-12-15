from pydantic import BaseModel

class User:
    def __init__(self,
                 id:int,
                 first_name:str,
                 last_name:str,
                 email:str,
                 age:int,
                 address:str,
                 color:str) -> None:
        
        self.id  = id
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.age = age
        self.address = address
        self.color = color

    def fullname_output(self):
        return self.first_name + "-"+ self.last_name

    def update_address(self, address:str)-> None:
        self.address = address

    def update_person(self,first_name:str,last_name:str,email:str
                      ,age:int,address:str,color:str)-> None:
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.age = age
        self.address = address
        self.color = color


    #def user_info(self):
    #    return f"Id: {self.id}, first Name: {self.first_name}, lastname:{self.last_name} email : {self.email}, age : {self.age}, address: {self.address}" 

    def get_info(self)-> dict:
        return{
            "id" : self.id,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "email": self.email,
            "age": self.age,
            "address": self.address,
            "color":self.color

        }



#test
Assel = User(1,"assel","al zouabi","asselalzoabee@gmail.com",22,"köttershöhe 21","green")
louis = User(2,"louis","c gualdd","louisSmallOne@gmail.com",23,"Uk resident","orange")
Moataz = User(3,"moataz","majd","moataz.qasem@gmail.com",18,"Jordan resident","yellow")

#profitionall
user:  list[User]= [Assel,louis,Moataz]


def find_id(users: list[User],searchedId: int)-> User | None:

    for user in users:
        if  user.id == searchedId:
            return user

    return None

if __name__ == '__main__':
        

    #user.append(Assel)
    #user.append(louis)
    #user.append(Moataz)

    for use in user:
        print(use.get_info())



    #test
    print(Assel.fullname_output())
    print(Assel.address)
    Assel.update_address("42279")
    print(Assel.address)



    # result = find_id(user,1)

    # if result is not None:
    #     print(result.get_info())
    # else:
    #     print("user not found")



    while True:
        
        search_id = input("id der gesucht wird").strip()
                
        if search_id.lower() =="exit":
            break
        try:
            search_id = int(search_id)
        except ValueError:
            print("valid number")
            continue

        result = find_id(user,search_id)


        if result is not None:
            print("hi", result.get_info())
        else:
            print("my man the user id doesnt exist")




                