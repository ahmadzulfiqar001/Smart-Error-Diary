"""
Error Explainer Module - Smart Error Diary
Provides beginner-friendly explanations for common Python errors.
"""

from typing import Dict, Tuple

# Knowledge base of common Python errors
ERROR_KNOWLEDGE_BASE: Dict[str, Dict] = {
    "TypeError": {
        "explanation": "A TypeError occurs when you try to perform an operation on a value of the wrong type. For example, trying to add a string to a number, or calling a method that doesn't exist for that type.",
        "common_causes": [
            "Trying to concatenate a string with a number without converting",
            "Calling a method on None instead of the expected object",
            "Passing the wrong number of arguments to a function",
            "Using an operator between incompatible types",
            "Trying to iterate over a non-iterable object"
        ],
        "fix_suggestions": [
            "Use str() to convert numbers to strings before concatenation",
            "Use int() or float() to convert strings to numbers",
            "Check if your variable is None before calling methods",
            "Verify the function signature and pass the correct arguments",
            "Use type() to check variable types when debugging"
        ],
        "example": "# Wrong:\nresult = 'Age: ' + 25\n\n# Correct:\nresult = 'Age: ' + str(25)"
    },
    
    "NameError": {
        "explanation": "A NameError occurs when Python cannot find a variable or function name that you're trying to use. This usually means the name wasn't defined, or there's a typo in the name.",
        "common_causes": [
            "Typo in variable or function name",
            "Using a variable before it's defined",
            "Variable defined inside a function but used outside (scope issue)",
            "Forgetting to import a module or function",
            "Case sensitivity issues (Python is case-sensitive)"
        ],
        "fix_suggestions": [
            "Double-check the spelling of your variable/function names",
            "Make sure to define variables before using them",
            "Check if the variable is in the correct scope",
            "Add the necessary import statement at the top of your file",
            "Remember: 'myVar' and 'myvar' are different in Python"
        ],
        "example": "# Wrong:\nprint(mesage)  # typo: 'mesage' instead of 'message'\n\n# Correct:\nmessage = 'Hello'\nprint(message)"
    },
    
    "ValueError": {
        "explanation": "A ValueError occurs when a function receives an argument of the correct type but with an inappropriate value. For example, trying to convert a non-numeric string to an integer.",
        "common_causes": [
            "Converting a non-numeric string to int/float",
            "Passing an invalid value to a function",
            "List operations with invalid values",
            "Invalid format strings",
            "Math operations with invalid values"
        ],
        "fix_suggestions": [
            "Validate input before converting (e.g., use .isdigit() for strings)",
            "Use try/except to handle conversion errors gracefully",
            "Check the function documentation for valid input values",
            "Print the value before the error to see what's wrong",
            "Use input validation to prevent invalid data"
        ],
        "example": "# Wrong:\nnum = int('hello')  # 'hello' cannot be converted to int\n\n# Correct:\ntext = '42'\nif text.isdigit():\n    num = int(text)"
    },
    
    "IndexError": {
        "explanation": "An IndexError occurs when you try to access an index that doesn't exist in a list, tuple, or string. Remember, Python uses zero-based indexing!",
        "common_causes": [
            "Accessing an index that's too large for the list",
            "Forgetting that indexing starts at 0, not 1",
            "Using a negative index that's too small",
            "Accessing an empty list",
            "Off-by-one errors in loops"
        ],
        "fix_suggestions": [
            "Check the length of your list with len() before accessing",
            "Remember: for a list of 5 items, valid indices are 0-4",
            "Use 'if list:' to check if a list is not empty",
            "Consider using list[-1] to safely get the last item",
            "Use try/except IndexError for error handling"
        ],
        "example": "# Wrong:\ncolors = ['red', 'green', 'blue']\nprint(colors[3])  # Index 3 doesn't exist!\n\n# Correct:\nif len(colors) > 3:\n    print(colors[3])\nelse:\n    print('Index out of range')"
    },
    
    "KeyError": {
        "explanation": "A KeyError occurs when you try to access a dictionary key that doesn't exist. This is similar to IndexError but for dictionaries.",
        "common_causes": [
            "Typo in the dictionary key name",
            "Accessing a key before it's added to the dictionary",
            "Case sensitivity in key names",
            "Using the wrong data type as a key",
            "Assuming a key exists without checking"
        ],
        "fix_suggestions": [
            "Use dict.get('key') instead of dict['key'] to avoid errors",
            "Use 'if key in dict:' to check before accessing",
            "Use dict.get('key', default_value) to provide a fallback",
            "Print dict.keys() to see available keys",
            "Use try/except KeyError for error handling"
        ],
        "example": "# Wrong:\nuser = {'name': 'John'}\nprint(user['age'])  # 'age' key doesn't exist!\n\n# Correct:\nprint(user.get('age', 'Not specified'))"
    },
    
    "AttributeError": {
        "explanation": "An AttributeError occurs when you try to access an attribute or method that doesn't exist on an object. This often happens when an object is None or a different type than expected.",
        "common_causes": [
            "Calling a method on None",
            "Typo in the method or attribute name",
            "Using a method that doesn't exist for that type",
            "Object is a different type than you expected",
            "Forgetting parentheses when calling a function that returns an object"
        ],
        "fix_suggestions": [
            "Check if the object is None: 'if obj is not None:'",
            "Verify the object type with type() or isinstance()",
            "Check the documentation for available methods",
            "Use dir(object) to see all available attributes",
            "Make sure function calls have parentheses"
        ],
        "example": "# Wrong:\nresult = some_function()  # Returns None\nresult.process()  # Can't call method on None!\n\n# Correct:\nresult = some_function()\nif result is not None:\n    result.process()"
    },
    
    "ImportError": {
        "explanation": "An ImportError occurs when Python cannot find or load a module you're trying to import. This could be a built-in module, an installed package, or your own file.",
        "common_causes": [
            "Module/package is not installed",
            "Typo in the module name",
            "Wrong import path for your own modules",
            "Circular import issues",
            "Virtual environment not activated"
        ],
        "fix_suggestions": [
            "Install the package: pip install package_name",
            "Check the spelling of the module name",
            "Verify the file exists and is in the correct location",
            "Check if your virtual environment is activated",
            "For local imports, make sure __init__.py exists in packages"
        ],
        "example": "# If module not installed:\n# Run: pip install requests\n\n# Wrong path:\nfrom mypackge import module  # typo!\n\n# Correct:\nfrom mypackage import module"
    },
    
    "ZeroDivisionError": {
        "explanation": "A ZeroDivisionError occurs when you try to divide a number by zero. In mathematics, division by zero is undefined, and Python raises this error to prevent it.",
        "common_causes": [
            "Dividing by a variable that becomes zero",
            "Using modulo (%) with zero",
            "Not checking if denominator is zero before dividing",
            "Calculations that unexpectedly result in zero",
            "Integer division (//) by zero"
        ],
        "fix_suggestions": [
            "Always check if the denominator is zero before dividing",
            "Use a try/except block to handle the error",
            "Provide a default value when the denominator is zero",
            "Add input validation to prevent zero values",
            "Consider what zero means in your context"
        ],
        "example": "# Wrong:\nresult = 100 / user_input  # What if user_input is 0?\n\n# Correct:\nif user_input != 0:\n    result = 100 / user_input\nelse:\n    result = 0  # or handle appropriately"
    },
    
    "FileNotFoundError": {
        "explanation": "A FileNotFoundError occurs when Python cannot find a file you're trying to open or access. The file might not exist, or the path might be incorrect.",
        "common_causes": [
            "File doesn't exist at the specified path",
            "Typo in the filename or path",
            "Using relative path when absolute path is needed",
            "Wrong working directory",
            "File was deleted or moved"
        ],
        "fix_suggestions": [
            "Use os.path.exists() to check if file exists first",
            "Print the full path to verify it's correct",
            "Use absolute paths for reliability",
            "Check your current working directory with os.getcwd()",
            "Use pathlib for cross-platform path handling"
        ],
        "example": "# Wrong:\nwith open('data.txt') as f:\n    content = f.read()\n\n# Correct:\nimport os\n\nfile_path = 'data.txt'\nif os.path.exists(file_path):\n    with open(file_path) as f:\n        content = f.read()\nelse:\n    print(f'File not found: {file_path}')"
    },
    
    "SyntaxError": {
        "explanation": "A SyntaxError occurs when Python cannot understand your code due to incorrect syntax. This is detected before the code runs, during the parsing phase.",
        "common_causes": [
            "Missing colons after if, for, while, def, class statements",
            "Mismatched parentheses, brackets, or quotes",
            "Using = instead of == in conditions",
            "Incorrect indentation",
            "Invalid Python syntax (e.g., using keywords as variable names)"
        ],
        "fix_suggestions": [
            "Check for missing colons at the end of statements",
            "Verify all parentheses and brackets are matched",
            "Use == for comparison, = for assignment",
            "Ensure consistent indentation (use 4 spaces)",
            "Don't use reserved keywords as variable names"
        ],
        "example": "# Wrong:\nif x == 5\n    print('Five')  # Missing colon!\n\n# Correct:\nif x == 5:\n    print('Five')"
    },
    
    "IndentationError": {
        "explanation": "An IndentationError occurs when your code's indentation is inconsistent or incorrect. Python uses indentation to define code blocks, so proper spacing is essential.",
        "common_causes": [
            "Mixing tabs and spaces",
            "Inconsistent indentation levels",
            "Missing indentation after : statements",
            "Extra or unexpected indentation",
            "Copy-pasting code with different indentation"
        ],
        "fix_suggestions": [
            "Use 4 spaces for each indentation level (PEP 8 standard)",
            "Configure your editor to use spaces instead of tabs",
            "Check for invisible tab/space characters",
            "Use 'Show whitespace' feature in your editor",
            "Re-indent the entire file if needed"
        ],
        "example": "# Wrong:\ndef greet():\nprint('Hello')  # Not indented!\n\n# Correct:\ndef greet():\n    print('Hello')  # Properly indented"
    },
    
    "RecursionError": {
        "explanation": "A RecursionError occurs when a function calls itself too many times (infinite recursion). Python has a limit on recursion depth to prevent stack overflow.",
        "common_causes": [
            "Missing or incorrect base case in recursive function",
            "Base case is never reached",
            "Recursive call doesn't move toward base case",
            "Accidental infinite recursion",
            "Recursion depth exceeds Python's limit"
        ],
        "fix_suggestions": [
            "Always define a clear base case that stops recursion",
            "Ensure each recursive call moves toward the base case",
            "Consider using iteration instead of recursion",
            "Use sys.setrecursionlimit() if you need more depth",
            "Add print statements to trace the recursion"
        ],
        "example": "# Wrong:\ndef countdown(n):\n    print(n)\n    countdown(n - 1)  # Never stops!\n\n# Correct:\ndef countdown(n):\n    if n <= 0:  # Base case\n        return\n    print(n)\n    countdown(n - 1)"
    }
}


def get_error_explanation(error_type: str) -> Dict:
    """
    Get the explanation for a specific error type.
    Returns a dictionary with explanation, causes, suggestions, and example.
    """
    # Clean up error type (remove 'Error' suffix if searching)
    clean_type = error_type.strip()
    
    # Direct match
    if clean_type in ERROR_KNOWLEDGE_BASE:
        return ERROR_KNOWLEDGE_BASE[clean_type]
    
    # Try adding 'Error' suffix
    if not clean_type.endswith("Error"):
        with_error = clean_type + "Error"
        if with_error in ERROR_KNOWLEDGE_BASE:
            return ERROR_KNOWLEDGE_BASE[with_error]
    
    # Return generic explanation for unknown errors
    return {
        "explanation": f"A {error_type} occurred. This error type is not in our knowledge base, but the error message should help identify the problem.",
        "common_causes": [
            "Check the error message for specific details",
            "Review the code at the line number mentioned",
            "Search online for this specific error type"
        ],
        "fix_suggestions": [
            "Read the error message carefully",
            "Check the Python documentation for this error type",
            "Search Stack Overflow for similar issues",
            "Add print statements to debug the code"
        ],
        "example": "# No specific example available for this error type"
    }


def format_explanation_text(error_info: Dict) -> str:
    """
    Format the error explanation as readable text.
    """
    lines = []
    
    lines.append("📖 EXPLANATION:")
    lines.append(error_info.get("explanation", "No explanation available."))
    lines.append("")
    
    lines.append("❓ COMMON CAUSES:")
    for i, cause in enumerate(error_info.get("common_causes", []), 1):
        lines.append(f"  {i}. {cause}")
    lines.append("")
    
    lines.append("💡 HOW TO FIX:")
    for i, fix in enumerate(error_info.get("fix_suggestions", []), 1):
        lines.append(f"  {i}. {fix}")
    lines.append("")
    
    if "example" in error_info:
        lines.append("📝 EXAMPLE:")
        lines.append(error_info["example"])
    
    return "\n".join(lines)


def get_learning_tip(error_type: str, occurrence_count: int) -> str:
    """
    Generate a learning tip based on error type and how often it occurs.
    """
    tips = {
        "TypeError": [
            "💡 Tip: Use type hints in your functions to catch type errors early!",
            "💡 Pro Tip: Consider using mypy for static type checking.",
            "💡 Master Tip: Create custom type conversion functions for cleaner code."
        ],
        "NameError": [
            "💡 Tip: Use a good IDE with auto-complete to avoid typos!",
            "💡 Pro Tip: Define variables at the top of their scope for clarity.",
            "💡 Master Tip: Use linters like pylint to catch undefined names."
        ],
        "IndexError": [
            "💡 Tip: Always check list length before accessing by index!",
            "💡 Pro Tip: Use enumerate() instead of range(len()) for safer iteration.",
            "💡 Master Tip: Consider using list comprehensions to avoid index issues."
        ],
        "KeyError": [
            "💡 Tip: Use dict.get(key, default) for safer dictionary access!",
            "💡 Pro Tip: Use defaultdict from collections for automatic defaults.",
            "💡 Master Tip: Consider dataclasses for structured data instead of dicts."
        ],
        "ValueError": [
            "💡 Tip: Always validate user input before processing!",
            "💡 Pro Tip: Use try/except for input conversion.",
            "💡 Master Tip: Create validation functions for reusable input checking."
        ]
    }
    
    default_tips = [
        "💡 Tip: Read error messages carefully - they tell you exactly what's wrong!",
        "💡 Pro Tip: Use a debugger to step through your code line by line.",
        "💡 Master Tip: Write unit tests to catch errors before they happen."
    ]
    
    error_tips = tips.get(error_type, default_tips)
    
    # Select tip based on occurrence count
    if occurrence_count <= 2:
        return error_tips[0]
    elif occurrence_count <= 5:
        return error_tips[1] if len(error_tips) > 1 else error_tips[0]
    else:
        return error_tips[-1]


def get_all_error_types() -> list:
    """Get a list of all error types in the knowledge base."""
    return list(ERROR_KNOWLEDGE_BASE.keys())
