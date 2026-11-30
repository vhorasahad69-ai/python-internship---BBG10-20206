def make_greeting(language):
    def greet(name):
        if language == "hindi":
            print("Namaste,", name)
        else:
            print("Hellow,", name)
            return greet

english_greeting = 
make_ greeting("english")
hindi_greeting = 
make_greeting("Hindi")

english_greeting("Rahul")
hindi_greeting("Rahul")