# This script demonstrates a ZeroDivisionError
# Running this will trigger an error that will be captured by Smart Error Diary

def calculate_average():
    total = 100
    count = 0
    
    # ZeroDivisionError: division by zero
    average = total / count
    return average

if __name__ == "__main__":
    avg = calculate_average()
    print(f"Average: {avg}")
