# This script demonstrates a ValueError
# Running this will trigger an error that will be captured by Smart Error Diary

def convert_user_input():
    user_input = "hello"
    
    # ValueError: invalid literal for int() with base 10
    number = int(user_input)
    return number * 2

if __name__ == "__main__":
    result = convert_user_input()
    print(f"Result: {result}")
