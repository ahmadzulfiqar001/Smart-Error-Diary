"""
Error Runner Module - Smart Error Diary
Executes Python scripts and captures runtime errors.
"""

import subprocess
import sys
import re
import os
from typing import Dict, Optional, Tuple
from datetime import datetime

import database
import error_explainer


def parse_traceback(traceback_text: str) -> Dict:
    """
    Parse a Python traceback and extract error information.
    
    Returns a dictionary with:
    - error_type: The type of error (e.g., 'ValueError')
    - error_message: The error message
    - file_name: The file where the error occurred
    - line_number: The line number of the error
    - full_traceback: The complete traceback text
    """
    result = {
        "error_type": None,
        "error_message": None,
        "file_name": None,
        "line_number": None,
        "full_traceback": traceback_text
    }
    
    # Pattern to match the error type and message at the end
    # Examples: "ValueError: invalid literal for int()"
    error_pattern = r'(\w+Error|\w+Exception): (.+?)(?:\n|$)'
    error_match = re.search(error_pattern, traceback_text, re.DOTALL)
    
    if error_match:
        result["error_type"] = error_match.group(1)
        result["error_message"] = error_match.group(2).strip()
    
    # Pattern to match file and line information
    # Example: File "script.py", line 10, in <module>
    file_pattern = r'File "(.+?)", line (\d+)'
    file_matches = re.findall(file_pattern, traceback_text)
    
    if file_matches:
        # Take the last match (usually the actual error location)
        last_match = file_matches[-1]
        result["file_name"] = os.path.basename(last_match[0])
        result["line_number"] = int(last_match[1])
    
    # Handle SyntaxError separately (different format)
    if "SyntaxError" in traceback_text:
        result["error_type"] = "SyntaxError"
        syntax_msg = re.search(r'SyntaxError: (.+?)(?:\n|$)', traceback_text)
        if syntax_msg:
            result["error_message"] = syntax_msg.group(1).strip()
    
    # Handle IndentationError
    if "IndentationError" in traceback_text:
        result["error_type"] = "IndentationError"
        indent_msg = re.search(r'IndentationError: (.+?)(?:\n|$)', traceback_text)
        if indent_msg:
            result["error_message"] = indent_msg.group(1).strip()
    
    return result


def run_python_script(
    script_path: str,
    project_name: str = "Default",
    timeout: int = 30
) -> Tuple[bool, str, Optional[Dict]]:
    """
    Execute a Python script and capture any errors.
    
    Args:
        script_path: Path to the Python script to execute
        project_name: Name of the project for categorization
        timeout: Maximum execution time in seconds
    
    Returns:
        Tuple of (success: bool, output: str, error_info: Optional[Dict])
        - success: True if script ran without errors
        - output: The stdout/stderr output
        - error_info: Parsed error information if an error occurred
    """
    if not os.path.exists(script_path):
        return False, f"File not found: {script_path}", {
            "error_type": "FileNotFoundError",
            "error_message": f"No such file or directory: '{script_path}'",
            "file_name": os.path.basename(script_path),
            "line_number": 0,
            "full_traceback": f"FileNotFoundError: No such file or directory: '{script_path}'"
        }
    
    try:
        # Run the script as a subprocess
        result = subprocess.run(
            [sys.executable, script_path],
            capture_output=True,
            text=True,
            timeout=timeout,
            cwd=os.path.dirname(os.path.abspath(script_path)) or "."
        )
        
        # Combine stdout and stderr
        output = result.stdout + result.stderr
        
        if result.returncode != 0:
            # Error occurred
            error_info = parse_traceback(result.stderr)
            
            # Get explanation for the error
            if error_info["error_type"]:
                explanation_data = error_explainer.get_error_explanation(
                    error_info["error_type"]
                )
                error_info["explanation"] = explanation_data.get("explanation", "")
                error_info["common_causes"] = "\n".join(
                    explanation_data.get("common_causes", [])
                )
                error_info["fix_suggestions"] = "\n".join(
                    explanation_data.get("fix_suggestions", [])
                )
            
            # Save to database
            database.add_error(
                error_type=error_info.get("error_type", "Unknown"),
                error_message=error_info.get("error_message", "Unknown error"),
                file_name=error_info.get("file_name"),
                line_number=error_info.get("line_number"),
                full_traceback=error_info.get("full_traceback"),
                explanation=error_info.get("explanation"),
                common_causes=error_info.get("common_causes"),
                fix_suggestions=error_info.get("fix_suggestions"),
                project_name=project_name
            )
            
            return False, output, error_info
        else:
            # Success - no errors
            return True, output, None
            
    except subprocess.TimeoutExpired:
        error_info = {
            "error_type": "TimeoutError",
            "error_message": f"Script execution exceeded {timeout} seconds",
            "file_name": os.path.basename(script_path),
            "line_number": None,
            "full_traceback": f"TimeoutError: Script execution exceeded {timeout} seconds"
        }
        
        # Save timeout error
        database.add_error(
            error_type="TimeoutError",
            error_message=f"Script execution exceeded {timeout} seconds",
            file_name=os.path.basename(script_path),
            project_name=project_name,
            full_traceback=error_info["full_traceback"]
        )
        
        return False, f"Timeout: Script exceeded {timeout} seconds", error_info
        
    except Exception as e:
        error_info = {
            "error_type": type(e).__name__,
            "error_message": str(e),
            "file_name": os.path.basename(script_path),
            "line_number": None,
            "full_traceback": str(e)
        }
        return False, f"Execution error: {str(e)}", error_info


def run_python_code(
    code: str,
    project_name: str = "Default",
    timeout: int = 30
) -> Tuple[bool, str, Optional[Dict]]:
    """
    Execute Python code from a string and capture any errors.
    
    Args:
        code: Python code to execute
        project_name: Name of the project for categorization
        timeout: Maximum execution time in seconds
    
    Returns:
        Same as run_python_script
    """
    import tempfile
    
    # Create a temporary file with the code
    with tempfile.NamedTemporaryFile(
        mode='w',
        suffix='.py',
        delete=False,
        encoding='utf-8'
    ) as f:
        f.write(code)
        temp_path = f.name
    
    try:
        # Run the temporary file
        return run_python_script(temp_path, project_name, timeout)
    finally:
        # Clean up the temporary file
        try:
            os.unlink(temp_path)
        except:
            pass


def get_error_context(file_path: str, line_number: int, context_lines: int = 3) -> str:
    """
    Get the code context around an error line.
    
    Args:
        file_path: Path to the source file
        line_number: The line number where the error occurred
        context_lines: Number of lines before and after to include
    
    Returns:
        String with the code context, with the error line marked
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        start = max(0, line_number - context_lines - 1)
        end = min(len(lines), line_number + context_lines)
        
        context = []
        for i in range(start, end):
            line_num = i + 1
            prefix = ">>> " if line_num == line_number else "    "
            context.append(f"{prefix}{line_num:4d} | {lines[i].rstrip()}")
        
        return "\n".join(context)
        
    except Exception as e:
        return f"Could not read file: {str(e)}"
