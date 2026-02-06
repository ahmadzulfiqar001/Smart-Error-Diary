"""
Database Module - Smart Error Diary
Handles SQLite database operations for error storage and retrieval.
"""

import sqlite3
import csv
from datetime import datetime
from typing import List, Dict, Optional, Tuple
import os

# Database file path
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "errors.db")


def get_connection() -> sqlite3.Connection:
    """Create and return a database connection."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_database() -> None:
    """Initialize the database with required tables."""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS errors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            error_type TEXT NOT NULL,
            error_message TEXT NOT NULL,
            file_name TEXT,
            line_number INTEGER,
            full_traceback TEXT,
            explanation TEXT,
            common_causes TEXT,
            fix_suggestions TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            project_name TEXT DEFAULT 'Default'
        )
    """)
    
    conn.commit()
    conn.close()


def add_error(
    error_type: str,
    error_message: str,
    file_name: Optional[str] = None,
    line_number: Optional[int] = None,
    full_traceback: Optional[str] = None,
    explanation: Optional[str] = None,
    common_causes: Optional[str] = None,
    fix_suggestions: Optional[str] = None,
    project_name: str = "Default"
) -> int:
    """
    Add a new error to the database.
    Returns the ID of the newly inserted error.
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        INSERT INTO errors (
            error_type, error_message, file_name, line_number,
            full_traceback, explanation, common_causes, fix_suggestions,
            timestamp, project_name
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        error_type, error_message, file_name, line_number,
        full_traceback, explanation, common_causes, fix_suggestions,
        datetime.now().isoformat(), project_name
    ))
    
    error_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return error_id


def get_all_errors(limit: Optional[int] = None) -> List[Dict]:
    """Retrieve all errors from the database, sorted by most recent."""
    conn = get_connection()
    cursor = conn.cursor()
    
    query = "SELECT * FROM errors ORDER BY timestamp DESC"
    if limit:
        query += f" LIMIT {limit}"
    
    cursor.execute(query)
    rows = cursor.fetchall()
    conn.close()
    
    return [dict(row) for row in rows]


def get_error_by_id(error_id: int) -> Optional[Dict]:
    """Retrieve a specific error by its ID."""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM errors WHERE id = ?", (error_id,))
    row = cursor.fetchone()
    conn.close()
    
    return dict(row) if row else None


def search_errors(
    query: Optional[str] = None,
    error_type: Optional[str] = None,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    project_name: Optional[str] = None
) -> List[Dict]:
    """
    Search errors with various filters.
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    sql = "SELECT * FROM errors WHERE 1=1"
    params = []
    
    if query:
        sql += " AND (error_message LIKE ? OR full_traceback LIKE ?)"
        params.extend([f"%{query}%", f"%{query}%"])
    
    if error_type:
        sql += " AND error_type = ?"
        params.append(error_type)
    
    if start_date:
        sql += " AND timestamp >= ?"
        params.append(start_date)
    
    if end_date:
        sql += " AND timestamp <= ?"
        params.append(end_date)
    
    if project_name:
        sql += " AND project_name = ?"
        params.append(project_name)
    
    sql += " ORDER BY timestamp DESC"
    
    cursor.execute(sql, params)
    rows = cursor.fetchall()
    conn.close()
    
    return [dict(row) for row in rows]


def delete_error(error_id: int) -> bool:
    """Delete an error by its ID."""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("DELETE FROM errors WHERE id = ?", (error_id,))
    affected = cursor.rowcount
    
    conn.commit()
    conn.close()
    
    return affected > 0


def get_unique_error_types() -> List[str]:
    """Get list of unique error types in the database."""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT DISTINCT error_type FROM errors ORDER BY error_type")
    rows = cursor.fetchall()
    conn.close()
    
    return [row["error_type"] for row in rows]


def get_unique_projects() -> List[str]:
    """Get list of unique project names in the database."""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT DISTINCT project_name FROM errors ORDER BY project_name")
    rows = cursor.fetchall()
    conn.close()
    
    return [row["project_name"] for row in rows]


def get_error_count() -> int:
    """Get total number of errors in the database."""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) as count FROM errors")
    row = cursor.fetchone()
    conn.close()
    
    return row["count"] if row else 0


def export_to_csv(
    filepath: str,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None
) -> int:
    """
    Export errors to a CSV file.
    Returns the number of errors exported.
    """
    errors = search_errors(start_date=start_date, end_date=end_date)
    
    if not errors:
        return 0
    
    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=errors[0].keys())
        writer.writeheader()
        writer.writerows(errors)
    
    return len(errors)


def get_errors_as_csv_string(
    start_date: Optional[str] = None,
    end_date: Optional[str] = None
) -> str:
    """
    Get errors as a CSV string for download.
    """
    import io
    
    errors = search_errors(start_date=start_date, end_date=end_date)
    
    if not errors:
        return ""
    
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=errors[0].keys())
    writer.writeheader()
    writer.writerows(errors)
    
    return output.getvalue()


# Initialize database on module import
init_database()
