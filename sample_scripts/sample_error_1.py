# This script demonstrates a TypeError
# Running this will trigger an error that will be captured by Smart Error Diary

def calculate_age_message():
    name = "Alice"
    age = 25
    
    # TypeError: can only concatenate str (not "int") to str
    message = "Hello, " + name + "! You are " + age + " years old."
    return message

if __name__ == "__main__":
    result = calculate_age_message()
    print(result)
