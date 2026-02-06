# This script demonstrates a NameError
# Running this will trigger an error that will be captured by Smart Error Diary

def greet_user():
    greeting = "Hello"
    
    # NameError: name 'username' is not defined
    full_greeting = greeting + ", " + username + "!"
    return full_greeting

if __name__ == "__main__":
    message = greet_user()
    print(message)
