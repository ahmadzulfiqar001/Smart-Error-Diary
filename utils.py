"""
Utilities Module - Smart Error Diary
Helper functions and constants used across the application.
"""

from datetime import datetime, timedelta
from typing import Optional

# ============== Color Scheme ==============

COLORS = {
    "primary": "#FF6B6B",        # Coral red
    "secondary": "#4ECDC4",      # Teal
    "accent": "#45B7D1",         # Sky blue
    "success": "#96CEB4",        # Sage green
    "warning": "#FFEAA7",        # Soft yellow
    "danger": "#E74C3C",         # Strong red
    "dark": "#0E1117",           # Dark background
    "card": "#1E2129",           # Card background
    "text": "#FAFAFA",           # Light text
    "text_muted": "#888888"      # Muted text
}

ERROR_TYPE_COLORS = {
    "TypeError": "#FF6B6B",
    "ValueError": "#E74C3C",
    "NameError": "#FFEAA7",
    "IndexError": "#45B7D1",
    "KeyError": "#4ECDC4",
    "AttributeError": "#DDA0DD",
    "ImportError": "#F7DC6F",
    "ZeroDivisionError": "#96CEB4",
    "FileNotFoundError": "#BB8FCE",
    "SyntaxError": "#FF8C00",
    "IndentationError": "#FF69B4",
    "RecursionError": "#00CED1"
}

ERROR_TYPE_ICONS = {
    "TypeError": "🔧",
    "ValueError": "❌",
    "NameError": "❓",
    "IndexError": "📍",
    "KeyError": "🔑",
    "AttributeError": "📎",
    "ImportError": "📦",
    "ZeroDivisionError": "➗",
    "FileNotFoundError": "📁",
    "SyntaxError": "✏️",
    "IndentationError": "↔️",
    "RecursionError": "🔄",
    "TimeoutError": "⏱️"
}


# ============== Date Formatting ==============

def format_timestamp(timestamp: str, format_type: str = "full") -> str:
    """
    Format a timestamp string into a human-readable format.
    
    Args:
        timestamp: ISO format timestamp string
        format_type: "full", "date", "time", or "relative"
    """
    try:
        dt = datetime.fromisoformat(timestamp)
        
        if format_type == "full":
            return dt.strftime("%B %d, %Y at %I:%M %p")
        elif format_type == "date":
            return dt.strftime("%B %d, %Y")
        elif format_type == "time":
            return dt.strftime("%I:%M %p")
        elif format_type == "relative":
            return get_relative_time(dt)
        elif format_type == "short":
            return dt.strftime("%m/%d/%Y %H:%M")
        else:
            return timestamp
    except:
        return timestamp


def get_relative_time(dt: datetime) -> str:
    """
    Get a human-readable relative time string.
    """
    now = datetime.now()
    diff = now - dt
    
    seconds = diff.total_seconds()
    
    if seconds < 60:
        return "Just now"
    elif seconds < 3600:
        minutes = int(seconds / 60)
        return f"{minutes} minute{'s' if minutes != 1 else ''} ago"
    elif seconds < 86400:
        hours = int(seconds / 3600)
        return f"{hours} hour{'s' if hours != 1 else ''} ago"
    elif seconds < 604800:
        days = int(seconds / 86400)
        return f"{days} day{'s' if days != 1 else ''} ago"
    elif seconds < 2592000:
        weeks = int(seconds / 604800)
        return f"{weeks} week{'s' if weeks != 1 else ''} ago"
    else:
        return dt.strftime("%B %d, %Y")


# ============== Learning Mode Tips ==============

LEARNING_TIPS = {
    "TypeError": {
        "beginner": [
            "🎯 Always check variable types with type() before operations",
            "📚 Learn about Python's type conversion functions: str(), int(), float()",
            "💡 Use f-strings for easy string formatting: f\"Value: {number}\""
        ],
        "intermediate": [
            "🔧 Consider using type hints to catch errors early",
            "📦 Explore the typing module for complex type annotations",
            "🧪 Write unit tests to validate types"
        ],
        "advanced": [
            "🏗️ Implement type guards and runtime type checking",
            "🔍 Use mypy for static type analysis",
            "📝 Create Protocol classes for structural typing"
        ]
    },
    "NameError": {
        "beginner": [
            "📝 Define variables before using them",
            "🔍 Python is case-sensitive: myVar ≠ myvar",
            "📦 Check your import statements"
        ],
        "intermediate": [
            "🎯 Understand Python's LEGB scope rules",
            "💡 Use IDE features like auto-complete",
            "🧪 Run a linter to catch undefined names"
        ],
        "advanced": [
            "🔧 Configure pylint or flake8 in your project",
            "📊 Set up pre-commit hooks for code quality",
            "🏗️ Use IDE extensions for real-time feedback"
        ]
    },
    "IndexError": {
        "beginner": [
            "📍 Remember: Python lists start at index 0",
            "📏 Use len() to check list length before accessing",
            "🔄 Use for item in list instead of for i in range"
        ],
        "intermediate": [
            "💡 Use list[-1] to safely access the last element",
            "🛡️ Implement bounds checking with try/except",
            "📝 Consider using enumerate() for index access"
        ],
        "advanced": [
            "🎯 Use numpy for advanced array operations",
            "🔧 Implement custom sequence types with __getitem__",
            "💪 Leverage itertools for complex iterations"
        ]
    },
    "KeyError": {
        "beginner": [
            "🔑 Use dict.get('key', default) for safe access",
            "❓ Check with 'if key in dict:' before accessing",
            "📋 Print dict.keys() to see available keys"
        ],
        "intermediate": [
            "📦 Explore collections.defaultdict",
            "🎯 Use dict.setdefault() for default values",
            "💡 Consider using dataclasses instead"
        ],
        "advanced": [
            "🔧 Implement __missing__ for custom behavior",
            "📊 Use ChainMap for layered dictionaries",
            "🏗️ Create typed dictionaries with TypedDict"
        ]
    },
    "ValueError": {
        "beginner": [
            "✅ Validate input before converting",
            "🔍 Use str.isdigit() before int()",
            "🛡️ Wrap conversions in try/except"
        ],
        "intermediate": [
            "📝 Create validation functions",
            "💡 Use pydantic for data validation",
            "🧪 Write input validation tests"
        ],
        "advanced": [
            "🔧 Implement custom validators",
            "📊 Use dataclasses with validators",
            "🏗️ Create a validation framework"
        ]
    }
}

DEFAULT_TIPS = {
    "beginner": [
        "📖 Read error messages carefully - they tell you what's wrong",
        "🔍 Print variables to understand their values",
        "💡 Break complex code into smaller pieces"
    ],
    "intermediate": [
        "🧪 Use a debugger to step through code",
        "📝 Write unit tests for your functions",
        "🔧 Set up logging for better error tracking"
    ],
    "advanced": [
        "📊 Use profiling tools to find issues",
        "🏗️ Implement comprehensive error handling",
        "🔍 Use static analysis tools in CI/CD"
    ]
}


def get_learning_tip(error_type: str, occurrence_count: int) -> str:
    """
    Get a learning tip based on error type and occurrence count.
    Higher counts suggest more advanced tips.
    """
    tips = LEARNING_TIPS.get(error_type, DEFAULT_TIPS)
    
    # Determine skill level based on occurrence count
    if occurrence_count <= 2:
        level = "beginner"
    elif occurrence_count <= 5:
        level = "intermediate"
    else:
        level = "advanced"
    
    level_tips = tips.get(level, tips.get("beginner", DEFAULT_TIPS["beginner"]))
    
    # Return a tip based on occurrence count to cycle through tips
    tip_index = (occurrence_count - 1) % len(level_tips)
    return level_tips[tip_index]


def get_error_icon(error_type: str) -> str:
    """Get the emoji icon for an error type."""
    return ERROR_TYPE_ICONS.get(error_type, "⚠️")


def get_error_color(error_type: str) -> str:
    """Get the color for an error type."""
    return ERROR_TYPE_COLORS.get(error_type, COLORS["primary"])


# ============== Severity Assessment ==============

ERROR_SEVERITY = {
    "SyntaxError": "high",
    "IndentationError": "high",
    "NameError": "medium",
    "TypeError": "medium",
    "ValueError": "medium",
    "IndexError": "low",
    "KeyError": "low",
    "AttributeError": "medium",
    "ImportError": "high",
    "ZeroDivisionError": "low",
    "FileNotFoundError": "medium",
    "RecursionError": "medium"
}


def get_error_severity(error_type: str) -> str:
    """Get the severity level of an error type."""
    return ERROR_SEVERITY.get(error_type, "medium")


def get_severity_badge(severity: str) -> str:
    """Get a colored badge string for severity."""
    badges = {
        "high": "🔴 High",
        "medium": "🟡 Medium",
        "low": "🟢 Low"
    }
    return badges.get(severity, "⚪ Unknown")


# ============== Progress Tracking ==============

def calculate_improvement_score(
    current_week_errors: int,
    previous_week_errors: int
) -> tuple:
    """
    Calculate an improvement score comparing two periods.
    Returns (score, direction, percentage).
    """
    if previous_week_errors == 0:
        if current_week_errors == 0:
            return (100, "stable", 0)
        else:
            return (0, "worse", 100)
    
    change = ((previous_week_errors - current_week_errors) / previous_week_errors) * 100
    
    if change > 0:
        direction = "better"
        score = min(100, 50 + change)
    elif change < 0:
        direction = "worse"
        score = max(0, 50 + change)
    else:
        direction = "stable"
        score = 50
    
    return (round(score), direction, abs(round(change)))


# ============== CSS Styles ==============

def get_custom_css() -> str:
    """Get custom CSS for the Streamlit app with premium glassmorphism effects."""
    return """
    <style>
        /* ============== Import Google Font ============== */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
        
        /* ============== Root Variables ============== */
        :root {
            --primary: #FF6B6B;
            --primary-glow: rgba(255, 107, 107, 0.4);
            --secondary: #4ECDC4;
            --accent: #45B7D1;
            --success: #00D26A;
            --warning: #FFB347;
            --danger: #FF4757;
            --dark-bg: #0a0a0f;
            --card-bg: rgba(30, 33, 41, 0.7);
            --glass-bg: rgba(255, 255, 255, 0.03);
            --glass-border: rgba(255, 255, 255, 0.08);
            --text-primary: #FAFAFA;
            --text-muted: #8B8B9A;
        }
        
        /* ============== Global Animations ============== */
        @keyframes fadeInUp {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.7; }
        }
        
        @keyframes shimmer {
            0% { background-position: -200% 0; }
            100% { background-position: 200% 0; }
        }
        
        @keyframes glow {
            0%, 100% { box-shadow: 0 0 20px var(--primary-glow); }
            50% { box-shadow: 0 0 40px var(--primary-glow), 0 0 60px rgba(255, 107, 107, 0.2); }
        }
        
        @keyframes float {
            0%, 100% { transform: translateY(0px); }
            50% { transform: translateY(-5px); }
        }
        
        /* ============== Main Container ============== */
        .main {
            background: linear-gradient(135deg, #0a0a0f 0%, #12121a 50%, #0a0a0f 100%);
            font-family: 'Inter', sans-serif;
        }
        
        .main::before {
            content: '';
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: 
                radial-gradient(ellipse at 20% 20%, rgba(255, 107, 107, 0.08) 0%, transparent 50%),
                radial-gradient(ellipse at 80% 80%, rgba(78, 205, 196, 0.08) 0%, transparent 50%),
                radial-gradient(ellipse at 50% 50%, rgba(69, 183, 209, 0.05) 0%, transparent 70%);
            pointer-events: none;
            z-index: -1;
        }
        
        /* ============== Glassmorphism Metric Cards ============== */
        div[data-testid="metric-container"] {
            background: linear-gradient(135deg, rgba(30, 33, 41, 0.8) 0%, rgba(40, 44, 52, 0.6) 100%);
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
            border: 1px solid rgba(255, 255, 255, 0.1);
            padding: 20px 25px;
            border-radius: 16px;
            box-shadow: 
                0 8px 32px rgba(0, 0, 0, 0.4),
                inset 0 1px 0 rgba(255, 255, 255, 0.1);
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            animation: fadeInUp 0.5s ease-out;
        }
        
        div[data-testid="metric-container"]:hover {
            transform: translateY(-4px) scale(1.02);
            box-shadow: 
                0 12px 40px rgba(0, 0, 0, 0.5),
                0 0 30px var(--primary-glow),
                inset 0 1px 0 rgba(255, 255, 255, 0.15);
            border-color: rgba(255, 107, 107, 0.3);
        }
        
        div[data-testid="metric-container"] > div {
            color: var(--text-primary);
        }
        
        div[data-testid="metric-container"] [data-testid="stMetricValue"] {
            font-size: 2rem !important;
            font-weight: 700 !important;
            background: linear-gradient(135deg, #FF6B6B 0%, #FF8E8E 50%, #4ECDC4 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        
        /* ============== Sidebar Glassmorphism ============== */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, rgba(16, 18, 27, 0.95) 0%, rgba(10, 10, 15, 0.98) 100%);
            backdrop-filter: blur(30px);
            border-right: 1px solid rgba(255, 255, 255, 0.05);
        }
        
        section[data-testid="stSidebar"]::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 200px;
            background: linear-gradient(180deg, rgba(255, 107, 107, 0.1) 0%, transparent 100%);
            pointer-events: none;
        }
        
        section[data-testid="stSidebar"] .stRadio > label {
            color: var(--text-primary);
            font-weight: 500;
            transition: all 0.2s ease;
        }
        
        section[data-testid="stSidebar"] .stRadio > div {
            gap: 8px;
        }
        
        section[data-testid="stSidebar"] .stRadio > div > label {
            background: rgba(255, 255, 255, 0.03);
            border: 1px solid rgba(255, 255, 255, 0.06);
            border-radius: 12px;
            padding: 12px 16px;
            transition: all 0.3s ease;
        }
        
        section[data-testid="stSidebar"] .stRadio > div > label:hover {
            background: rgba(255, 107, 107, 0.1);
            border-color: rgba(255, 107, 107, 0.3);
            transform: translateX(4px);
        }
        
        section[data-testid="stSidebar"] .stRadio > div > label[data-checked="true"] {
            background: linear-gradient(135deg, rgba(255, 107, 107, 0.2) 0%, rgba(255, 107, 107, 0.1) 100%);
            border-color: var(--primary);
            box-shadow: 0 0 20px rgba(255, 107, 107, 0.2);
        }
        
        /* ============== Premium Buttons ============== */
        .stButton > button {
            background: linear-gradient(135deg, #FF6B6B 0%, #E55555 50%, #FF6B6B 100%);
            background-size: 200% 200%;
            color: white;
            border: none;
            border-radius: 12px;
            padding: 12px 28px;
            font-weight: 600;
            font-size: 15px;
            letter-spacing: 0.3px;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            box-shadow: 0 4px 15px rgba(255, 107, 107, 0.3);
            position: relative;
            overflow: hidden;
        }
        
        .stButton > button::before {
            content: '';
            position: absolute;
            top: 0;
            left: -100%;
            width: 100%;
            height: 100%;
            background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
            transition: left 0.5s ease;
        }
        
        .stButton > button:hover {
            background-position: 100% 100%;
            transform: translateY(-3px);
            box-shadow: 0 8px 25px rgba(255, 107, 107, 0.5);
        }
        
        .stButton > button:hover::before {
            left: 100%;
        }
        
        .stButton > button:active {
            transform: translateY(-1px);
        }
        
        /* ============== Expander Styling ============== */
        .streamlit-expanderHeader {
            background: linear-gradient(135deg, rgba(30, 33, 41, 0.8) 0%, rgba(40, 44, 52, 0.6) 100%);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 12px;
            padding: 16px 20px;
            transition: all 0.3s ease;
        }
        
        .streamlit-expanderHeader:hover {
            background: linear-gradient(135deg, rgba(40, 44, 52, 0.9) 0%, rgba(50, 54, 62, 0.7) 100%);
            border-color: rgba(255, 107, 107, 0.3);
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
        }
        
        .streamlit-expanderContent {
            background: rgba(20, 22, 30, 0.6);
            border: 1px solid rgba(255, 255, 255, 0.05);
            border-top: none;
            border-radius: 0 0 12px 12px;
            backdrop-filter: blur(10px);
        }
        
        /* ============== Tab Styling ============== */
        .stTabs [data-baseweb="tab-list"] {
            gap: 8px;
            background: rgba(20, 22, 30, 0.5);
            padding: 8px;
            border-radius: 16px;
            border: 1px solid rgba(255, 255, 255, 0.05);
        }
        
        .stTabs [data-baseweb="tab"] {
            background: transparent;
            border-radius: 12px;
            padding: 12px 24px;
            color: var(--text-muted);
            font-weight: 500;
            transition: all 0.3s ease;
            border: 1px solid transparent;
        }
        
        .stTabs [data-baseweb="tab"]:hover {
            background: rgba(255, 255, 255, 0.05);
            color: var(--text-primary);
        }
        
        .stTabs [aria-selected="true"] {
            background: linear-gradient(135deg, var(--primary) 0%, #E55555 100%) !important;
            color: white !important;
            box-shadow: 0 4px 15px rgba(255, 107, 107, 0.4);
        }
        
        /* ============== Input Fields ============== */
        .stTextInput > div > div > input,
        .stTextArea > div > div > textarea,
        .stSelectbox > div > div {
            background: rgba(30, 33, 41, 0.6) !important;
            border: 1px solid rgba(255, 255, 255, 0.1) !important;
            border-radius: 12px !important;
            color: var(--text-primary) !important;
            padding: 12px 16px !important;
            transition: all 0.3s ease !important;
            backdrop-filter: blur(10px);
        }
        
        .stTextInput > div > div > input:focus,
        .stTextArea > div > div > textarea:focus {
            border-color: var(--primary) !important;
            box-shadow: 0 0 20px rgba(255, 107, 107, 0.2) !important;
        }
        
        /* ============== Headers with Gradient ============== */
        h1 {
            font-size: 2.5rem !important;
            font-weight: 700 !important;
            background: linear-gradient(135deg, #FFFFFF 0%, #FF6B6B 50%, #4ECDC4 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            margin-bottom: 1rem !important;
            animation: fadeInUp 0.6s ease-out;
        }
        
        h2 {
            color: var(--text-primary) !important;
            font-weight: 600 !important;
            position: relative;
            padding-left: 16px;
        }
        
        h2::before {
            content: '';
            position: absolute;
            left: 0;
            top: 50%;
            transform: translateY(-50%);
            width: 4px;
            height: 70%;
            background: linear-gradient(180deg, var(--primary) 0%, var(--secondary) 100%);
            border-radius: 2px;
        }
        
        h3 {
            color: var(--text-primary) !important;
            font-weight: 500 !important;
        }
        
        /* ============== Data Tables ============== */
        .dataframe {
            background: rgba(30, 33, 41, 0.6) !important;
            border-radius: 12px !important;
            overflow: hidden;
            border: 1px solid rgba(255, 255, 255, 0.08) !important;
        }
        
        .dataframe th {
            background: linear-gradient(135deg, rgba(40, 44, 52, 0.9) 0%, rgba(50, 54, 62, 0.8) 100%) !important;
            color: var(--text-primary) !important;
            font-weight: 600 !important;
            padding: 16px !important;
            border-bottom: 1px solid rgba(255, 255, 255, 0.1) !important;
        }
        
        .dataframe td {
            background: rgba(30, 33, 41, 0.4) !important;
            color: var(--text-primary) !important;
            padding: 14px !important;
            border-bottom: 1px solid rgba(255, 255, 255, 0.05) !important;
            transition: background 0.2s ease;
        }
        
        .dataframe tr:hover td {
            background: rgba(255, 107, 107, 0.08) !important;
        }
        
        /* ============== Info/Success/Warning Boxes ============== */
        .stAlert {
            background: rgba(30, 33, 41, 0.7) !important;
            backdrop-filter: blur(10px);
            border-radius: 12px !important;
            border: 1px solid rgba(255, 255, 255, 0.1) !important;
            padding: 16px 20px !important;
        }
        
        div[data-baseweb="notification"] {
            background: linear-gradient(135deg, rgba(30, 33, 41, 0.9) 0%, rgba(40, 44, 52, 0.8) 100%) !important;
            backdrop-filter: blur(20px);
            border: 1px solid rgba(255, 255, 255, 0.1) !important;
            border-radius: 12px !important;
        }
        
        /* ============== Code Blocks ============== */
        pre {
            background: linear-gradient(135deg, #0D1117 0%, #161B22 100%) !important;
            border: 1px solid rgba(255, 255, 255, 0.1) !important;
            border-radius: 12px !important;
            padding: 20px !important;
            box-shadow: inset 0 2px 10px rgba(0, 0, 0, 0.3);
        }
        
        code {
            color: #FF6B6B !important;
            background: rgba(255, 107, 107, 0.1) !important;
            padding: 2px 8px !important;
            border-radius: 6px !important;
            font-family: 'JetBrains Mono', 'Fira Code', monospace !important;
        }
        
        /* ============== File Uploader ============== */
        .stFileUploader {
            background: rgba(30, 33, 41, 0.5);
            border: 2px dashed rgba(255, 107, 107, 0.3);
            border-radius: 16px;
            padding: 30px;
            transition: all 0.3s ease;
        }
        
        .stFileUploader:hover {
            border-color: var(--primary);
            background: rgba(255, 107, 107, 0.05);
        }
        
        /* ============== Download Button ============== */
        .stDownloadButton > button {
            background: linear-gradient(135deg, #4ECDC4 0%, #44A08D 100%);
            border: none;
            border-radius: 12px;
            padding: 12px 28px;
            font-weight: 600;
            box-shadow: 0 4px 15px rgba(78, 205, 196, 0.3);
            transition: all 0.3s ease;
        }
        
        .stDownloadButton > button:hover {
            transform: translateY(-3px);
            box-shadow: 0 8px 25px rgba(78, 205, 196, 0.5);
        }
        
        /* ============== Slider ============== */
        .stSlider > div > div > div {
            background: linear-gradient(90deg, var(--primary) 0%, var(--secondary) 100%) !important;
        }
        
        /* ============== Custom Scrollbar ============== */
        ::-webkit-scrollbar {
            width: 10px;
            height: 10px;
        }
        
        ::-webkit-scrollbar-track {
            background: rgba(30, 33, 41, 0.5);
            border-radius: 5px;
        }
        
        ::-webkit-scrollbar-thumb {
            background: linear-gradient(180deg, var(--primary) 0%, #E55555 100%);
            border-radius: 5px;
            border: 2px solid rgba(30, 33, 41, 0.5);
        }
        
        ::-webkit-scrollbar-thumb:hover {
            background: linear-gradient(180deg, #FF8080 0%, var(--primary) 100%);
        }
        
        /* ============== Plotly Charts Container ============== */
        .js-plotly-plot {
            border-radius: 16px;
            overflow: hidden;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        }
        
        /* ============== Markdown Text ============== */
        .markdown-text-container {
            color: var(--text-primary);
        }
        
        p {
            color: var(--text-muted);
            line-height: 1.7;
        }
        
        strong {
            color: var(--text-primary);
            font-weight: 600;
        }
        
        /* ============== Links ============== */
        a {
            color: var(--primary) !important;
            text-decoration: none !important;
            transition: all 0.2s ease;
            position: relative;
        }
        
        a:hover {
            color: #FF8080 !important;
        }
        
        a::after {
            content: '';
            position: absolute;
            bottom: -2px;
            left: 0;
            width: 0;
            height: 2px;
            background: var(--primary);
            transition: width 0.3s ease;
        }
        
        a:hover::after {
            width: 100%;
        }
        
        /* ============== Divider ============== */
        hr {
            border: none;
            height: 1px;
            background: linear-gradient(90deg, transparent, rgba(255, 107, 107, 0.3), transparent);
            margin: 2rem 0;
        }
        
        /* ============== Selection ============== */
        ::selection {
            background: rgba(255, 107, 107, 0.3);
            color: white;
        }
        
        /* ============== Tooltip Styling ============== */
        [data-tooltip] {
            position: relative;
        }
        
        [data-tooltip]::after {
            content: attr(data-tooltip);
            position: absolute;
            background: rgba(20, 22, 30, 0.95);
            color: white;
            padding: 8px 12px;
            border-radius: 8px;
            font-size: 12px;
            white-space: nowrap;
            opacity: 0;
            pointer-events: none;
            transition: opacity 0.2s ease;
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.1);
        }
        
        [data-tooltip]:hover::after {
            opacity: 1;
        }
    </style>
    """
