# This script demonstrates an IndexError
# Running this will trigger an error that will be captured by Smart Error Diary

def get_favorite_color():
    colors = ["red", "green", "blue"]
    
    # IndexError: list index out of range
    favorite = colors[5]  # Only indices 0, 1, 2 are valid
    return favorite

if __name__ == "__main__":
    color = get_favorite_color()
    print(f"My favorite color is {color}")
