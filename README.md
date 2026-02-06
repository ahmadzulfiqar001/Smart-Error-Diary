# 🔍 Smart Error Diary

A **Python-based developer tool** that automatically captures, explains, and analyzes programming errors in a simple and user-friendly way.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## ✨ Features

### 🐛 Error Capture
- Run Python scripts directly through the tool
- Automatically capture and parse runtime errors
- Store error details including type, message, file, line number, and timestamp

### 💡 Smart Explanations
- Beginner-friendly error explanations
- Common causes for each error type
- Fix suggestions and code examples
- Covers 12+ common Python error types

### 📊 Analytics & Insights
- Error frequency charts
- Trend analysis over time
- Project-wise breakdown
- Activity heatmaps
- Most repeated error tracking

### 🎨 Modern Dashboard
- Clean, dark-themed Streamlit interface
- 6 navigation sections
- Interactive Plotly charts
- Searchable error history
- CSV export functionality

### 📚 Learning Mode
- Personalized tips based on your error patterns
- Progressive learning suggestions
- Code examples for each error type

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone or download this repository:**
   ```bash
   cd "smart error dairy"
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser** at `http://localhost:8501`

## 📁 Project Structure

```
smart error dairy/
├── app.py                 # Main Streamlit dashboard
├── database.py            # SQLite database operations
├── error_runner.py        # Script execution & error capture
├── error_explainer.py     # Error explanation engine
├── analytics.py           # Analytics & chart generation
├── utils.py               # Helper utilities & CSS
├── requirements.txt       # Python dependencies
├── README.md              # This file
├── errors.db              # SQLite database (auto-created)
├── .streamlit/
│   └── config.toml        # Streamlit theme config
└── sample_scripts/        # Test scripts for demos
    ├── sample_error_1.py  # TypeError example
    ├── sample_error_2.py  # NameError example
    ├── sample_error_3.py  # IndexError example
    ├── sample_error_4.py  # ValueError example
    └── sample_error_5.py  # ZeroDivisionError example
```

## 🎯 How to Use

### 1. Dashboard
View your error statistics at a glance - total errors, recent activity, and error distribution.

### 2. Run Script
- **Upload** a Python file or **write code** directly
- Click **Run** to execute
- Errors are automatically captured with explanations

### 3. Analytics
Explore interactive charts:
- Error frequency by type (bar chart)
- Error trends over time (line chart)
- Error distribution (pie chart)
- Project comparison
- Activity heatmap

### 4. Error History
- Search through all captured errors
- Filter by date, error type, or project
- View full tracebacks and explanations
- Delete individual errors

### 5. Export
Download your error data as CSV for external analysis.

### 6. Learning Mode
Get personalized tips based on your most common errors to improve your coding skills.

## 🔧 Supported Error Types

| Error Type | Description |
|------------|-------------|
| TypeError | Wrong type operations |
| ValueError | Invalid values |
| NameError | Undefined variables |
| IndexError | List index out of range |
| KeyError | Missing dictionary keys |
| AttributeError | Missing attributes |
| ImportError | Import failures |
| ZeroDivisionError | Division by zero |
| FileNotFoundError | Missing files |
| SyntaxError | Syntax mistakes |
| IndentationError | Indentation issues |
| RecursionError | Infinite recursion |

## 📷 Screenshots

The dashboard features:
- 🏠 Overview with quick stats
- 📊 Interactive Plotly charts
- 🔍 Searchable error history
- 💡 Smart explanations panel
- 📚 Learning recommendations

## 🛠️ Technologies Used

- **Python 3.8+** - Core programming language
- **Streamlit** - Web dashboard framework
- **Plotly** - Interactive visualizations
- **Pandas** - Data manipulation
- **SQLite** - Local database storage

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with ❤️ for developers who learn from their mistakes
- Inspired by the need for better error understanding
- Thanks to the Streamlit and Plotly communities

---

**Happy Debugging! 🐛➡️🦋**
