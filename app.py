"""
Smart Error Diary - Main Streamlit Dashboard
A developer tool for capturing, explaining, and analyzing Python errors.
"""

import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import os

# Import local modules
import database
import error_runner
import error_explainer
import analytics
import utils

# ============== Page Configuration ==============

st.set_page_config(
    page_title="Smart Error Diary",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply custom CSS
st.markdown(utils.get_custom_css(), unsafe_allow_html=True)

# ============== Sidebar Navigation ==============

with st.sidebar:
    st.markdown("# 🔍 Smart Error Diary")
    st.markdown("---")
    
    page = st.radio(
        "Navigation",
        ["🏠 Dashboard", "▶️ Run Script", "📊 Analytics", "🔍 Error History", "📤 Export", "📚 Learning Mode"],
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    
    # Quick stats in sidebar
    summary = analytics.get_analytics_summary()
    st.metric("Total Errors", summary["total_errors"])
    st.metric("This Week", summary["recent_errors_7d"])
    
    if summary["most_repeated"]:
        st.markdown(f"**Most Common:**")
        st.markdown(f"`{summary['most_repeated']['error_type']}`")
    
    st.markdown("---")
    st.markdown("*Made with ❤️ for developers*")


# ============== Dashboard Page ==============

if page == "🏠 Dashboard":
    st.title("🏠 Dashboard")
    st.markdown("Welcome to **Smart Error Diary** - Your personal error tracking companion!")
    
    # Quick Stats Row
    col1, col2, col3, col4 = st.columns(4)
    
    summary = analytics.get_analytics_summary()
    
    with col1:
        st.metric(
            "📊 Total Errors",
            summary["total_errors"],
            help="Total number of errors captured"
        )
    
    with col2:
        st.metric(
            "📅 Last 7 Days",
            summary["recent_errors_7d"],
            help="Errors in the past week"
        )
    
    with col3:
        st.metric(
            "🏷️ Error Types",
            summary["unique_error_types"],
            help="Number of unique error types"
        )
    
    with col4:
        if summary["most_repeated"]:
            st.metric(
                "🔥 Most Repeated",
                summary["most_repeated"]["error_type"],
                f"{summary['most_repeated']['count']} times"
            )
        else:
            st.metric("🔥 Most Repeated", "N/A")
    
    st.markdown("---")
    
    # Recent Errors & Chart Side by Side
    col_left, col_right = st.columns([1, 1])
    
    with col_left:
        st.subheader("📋 Recent Errors")
        
        recent_errors = database.get_all_errors(limit=5)
        
        if recent_errors:
            for error in recent_errors:
                icon = utils.get_error_icon(error["error_type"])
                time_str = utils.format_timestamp(error["timestamp"], "relative")
                
                with st.expander(f"{icon} {error['error_type']} - {time_str}", expanded=False):
                    st.markdown(f"**Message:** `{error['error_message'][:100]}...`" if len(error['error_message']) > 100 else f"**Message:** `{error['error_message']}`")
                    
                    if error["file_name"]:
                        st.markdown(f"**File:** `{error['file_name']}` - Line {error['line_number']}")
                    
                    if error["explanation"]:
                        st.info(error["explanation"][:300] + "..." if len(error["explanation"]) > 300 else error["explanation"])
        else:
            st.info("🎉 No errors recorded yet! Run a script to capture errors.")
    
    with col_right:
        st.subheader("📊 Error Distribution")
        fig = analytics.create_error_distribution_chart()
        st.plotly_chart(fig, use_container_width=True)
    
    # Trend Chart
    st.markdown("---")
    st.subheader("📈 Error Trends (Last 30 Days)")
    fig_trend = analytics.create_error_trend_chart(30)
    st.plotly_chart(fig_trend, use_container_width=True)


# ============== Run Script Page ==============

elif page == "▶️ Run Script":
    st.title("▶️ Run Python Script")
    st.markdown("Execute a Python script and automatically capture any errors.")
    
    # Project name input
    col1, col2 = st.columns([1, 2])
    with col1:
        project_name = st.text_input("Project Name", value="Default", help="Categorize errors by project")
    
    st.markdown("---")
    
    # Tab for different input methods
    tab1, tab2 = st.tabs(["📁 Upload File", "✏️ Write Code"])
    
    with tab1:
        uploaded_file = st.file_uploader(
            "Upload a Python script",
            type=["py"],
            help="Select a .py file to execute"
        )
        
        if uploaded_file:
            # Save uploaded file temporarily
            temp_path = os.path.join(os.path.dirname(__file__), "temp_script.py")
            with open(temp_path, "wb") as f:
                f.write(uploaded_file.read())
            
            st.code(open(temp_path, 'r').read(), language='python')
            
            if st.button("▶️ Run Script", type="primary", key="run_upload"):
                with st.spinner("Executing script..."):
                    success, output, error_info = error_runner.run_python_script(
                        temp_path, project_name
                    )
                
                if success:
                    st.success("✅ Script executed successfully!")
                    if output.strip():
                        st.subheader("Output:")
                        st.code(output, language="text")
                else:
                    st.error("❌ Error occurred during execution!")
                    
                    if error_info:
                        col1, col2 = st.columns([1, 1])
                        
                        with col1:
                            st.subheader("🐛 Error Details")
                            st.markdown(f"**Type:** `{error_info.get('error_type', 'Unknown')}`")
                            st.markdown(f"**Message:** `{error_info.get('error_message', 'Unknown')}`")
                            if error_info.get('file_name'):
                                st.markdown(f"**Location:** `{error_info['file_name']}` line {error_info.get('line_number', '?')}")
                            
                            st.subheader("📜 Full Traceback")
                            st.code(error_info.get('full_traceback', 'No traceback'), language="python")
                        
                        with col2:
                            st.subheader("💡 Explanation")
                            explanation = error_explainer.get_error_explanation(
                                error_info.get('error_type', '')
                            )
                            
                            st.info(explanation.get('explanation', 'No explanation available'))
                            
                            st.subheader("❓ Common Causes")
                            for cause in explanation.get('common_causes', []):
                                st.markdown(f"• {cause}")
                            
                            st.subheader("🔧 How to Fix")
                            for fix in explanation.get('fix_suggestions', []):
                                st.markdown(f"• {fix}")
                
                # Clean up temp file
                try:
                    os.unlink(temp_path)
                except:
                    pass
    
    with tab2:
        code = st.text_area(
            "Write your Python code here:",
            height=300,
            placeholder="# Enter your Python code here\nprint('Hello, World!')",
            key="code_input"
        )
        
        if st.button("▶️ Run Code", type="primary", key="run_code"):
            if code.strip():
                with st.spinner("Executing code..."):
                    success, output, error_info = error_runner.run_python_code(
                        code, project_name
                    )
                
                if success:
                    st.success("✅ Code executed successfully!")
                    if output.strip():
                        st.subheader("Output:")
                        st.code(output, language="text")
                else:
                    st.error("❌ Error occurred!")
                    
                    if error_info:
                        # Show error details
                        st.subheader("🐛 Error Details")
                        st.markdown(f"**Type:** `{error_info.get('error_type', 'Unknown')}`")
                        st.markdown(f"**Message:** `{error_info.get('error_message', 'Unknown')}`")
                        
                        st.subheader("📜 Full Traceback")
                        st.code(error_info.get('full_traceback', 'No traceback'), language="python")
                        
                        st.subheader("💡 Explanation")
                        explanation = error_explainer.get_error_explanation(
                            error_info.get('error_type', '')
                        )
                        st.info(explanation.get('explanation', 'No explanation available'))
                        
                        col1, col2 = st.columns(2)
                        with col1:
                            st.subheader("❓ Common Causes")
                            for cause in explanation.get('common_causes', []):
                                st.markdown(f"• {cause}")
                        with col2:
                            st.subheader("🔧 How to Fix")
                            for fix in explanation.get('fix_suggestions', []):
                                st.markdown(f"• {fix}")
            else:
                st.warning("Please enter some code to run.")


# ============== Analytics Page ==============

elif page == "📊 Analytics":
    st.title("📊 Analytics & Insights")
    st.markdown("Visualize your error patterns and track progress over time.")
    
    # Summary stats
    summary = analytics.get_analytics_summary()
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Errors", summary["total_errors"])
    with col2:
        st.metric("Last 7 Days", summary["recent_errors_7d"])
    with col3:
        st.metric("Last 30 Days", summary["recent_errors_30d"])
    with col4:
        st.metric("Unique Projects", summary["unique_projects"])
    
    st.markdown("---")
    
    # Charts row 1
    col_left, col_right = st.columns(2)
    
    with col_left:
        st.subheader("📊 Error Frequency by Type")
        fig_freq = analytics.create_error_frequency_chart()
        st.plotly_chart(fig_freq, use_container_width=True)
    
    with col_right:
        st.subheader("🥧 Error Distribution")
        fig_dist = analytics.create_error_distribution_chart()
        st.plotly_chart(fig_dist, use_container_width=True)
    
    st.markdown("---")
    
    # Charts row 2
    col_left2, col_right2 = st.columns(2)
    
    with col_left2:
        st.subheader("📈 Error Trends")
        days = st.slider("Select time range (days)", 7, 90, 30)
        fig_trend = analytics.create_error_trend_chart(days)
        st.plotly_chart(fig_trend, use_container_width=True)
    
    with col_right2:
        st.subheader("📁 Errors by Project")
        fig_project = analytics.create_project_comparison_chart()
        st.plotly_chart(fig_project, use_container_width=True)
    
    st.markdown("---")
    
    # Heatmap
    st.subheader("🗓️ Error Activity Heatmap")
    fig_heatmap = analytics.create_weekly_heatmap()
    st.plotly_chart(fig_heatmap, use_container_width=True)
    
    # Top Errors Table
    st.markdown("---")
    st.subheader("🏆 Top 5 Most Frequent Errors")
    
    top_errors = analytics.get_top_errors(5)
    if top_errors:
        df = pd.DataFrame(top_errors, columns=["Error Type", "Count"])
        df.index = df.index + 1
        df.index.name = "Rank"
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No errors recorded yet.")


# ============== Error History Page ==============

elif page == "🔍 Error History":
    st.title("🔍 Error History")
    st.markdown("Search and filter through your error history.")
    
    # Search and Filter Section
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        search_query = st.text_input("🔍 Search", placeholder="Search error messages...")
    
    with col2:
        error_types = ["All"] + database.get_unique_error_types()
        selected_type = st.selectbox("Error Type", error_types)
    
    with col3:
        projects = ["All"] + database.get_unique_projects()
        selected_project = st.selectbox("Project", projects)
    
    # Date filter
    col4, col5 = st.columns(2)
    with col4:
        start_date = st.date_input(
            "From Date",
            value=datetime.now() - timedelta(days=30)
        )
    with col5:
        end_date = st.date_input("To Date", value=datetime.now())
    
    st.markdown("---")
    
    # Search with filters
    errors = database.search_errors(
        query=search_query if search_query else None,
        error_type=selected_type if selected_type != "All" else None,
        start_date=start_date.isoformat() if start_date else None,
        end_date=(end_date + timedelta(days=1)).isoformat() if end_date else None,
        project_name=selected_project if selected_project != "All" else None
    )
    
    st.markdown(f"**Found {len(errors)} error(s)**")
    
    if errors:
        for error in errors:
            icon = utils.get_error_icon(error["error_type"])
            color = utils.get_error_color(error["error_type"])
            time_str = utils.format_timestamp(error["timestamp"], "short")
            
            with st.expander(f"{icon} **{error['error_type']}** - {error['file_name'] or 'Unknown'} - {time_str}"):
                col_a, col_b = st.columns([2, 1])
                
                with col_a:
                    st.markdown(f"**Error Message:**")
                    st.code(error["error_message"], language="text")
                    
                    if error["full_traceback"]:
                        st.markdown("**Full Traceback:**")
                        st.code(error["full_traceback"], language="python")
                
                with col_b:
                    st.markdown(f"**Project:** `{error['project_name']}`")
                    st.markdown(f"**File:** `{error['file_name'] or 'N/A'}`")
                    st.markdown(f"**Line:** `{error['line_number'] or 'N/A'}`")
                    st.markdown(f"**Time:** {utils.format_timestamp(error['timestamp'], 'full')}")
                
                if error["explanation"]:
                    st.markdown("---")
                    st.markdown("**💡 Explanation:**")
                    st.info(error["explanation"])
                
                if error["fix_suggestions"]:
                    st.markdown("**🔧 Fix Suggestions:**")
                    st.success(error["fix_suggestions"])
                
                # Delete button
                if st.button(f"🗑️ Delete", key=f"delete_{error['id']}"):
                    if database.delete_error(error["id"]):
                        st.success("Error deleted!")
                        st.rerun()
    else:
        st.info("No errors found matching your criteria.")


# ============== Export Page ==============

elif page == "📤 Export":
    st.title("📤 Export Data")
    st.markdown("Download your error data as CSV for external analysis.")
    
    col1, col2 = st.columns(2)
    
    with col1:
        export_start = st.date_input(
            "From Date",
            value=datetime.now() - timedelta(days=30),
            key="export_start"
        )
    
    with col2:
        export_end = st.date_input(
            "To Date",
            value=datetime.now(),
            key="export_end"
        )
    
    st.markdown("---")
    
    # Preview
    errors = database.search_errors(
        start_date=export_start.isoformat() if export_start else None,
        end_date=(export_end + timedelta(days=1)).isoformat() if export_end else None
    )
    
    st.markdown(f"**{len(errors)} error(s) will be exported**")
    
    if errors:
        # Show preview
        preview_df = pd.DataFrame(errors[:5])
        cols_to_show = ["id", "error_type", "error_message", "file_name", "timestamp"]
        cols_available = [c for c in cols_to_show if c in preview_df.columns]
        
        if cols_available:
            st.subheader("Preview (first 5 rows)")
            st.dataframe(preview_df[cols_available], use_container_width=True)
        
        # Download button
        csv_data = database.get_errors_as_csv_string(
            start_date=export_start.isoformat() if export_start else None,
            end_date=(export_end + timedelta(days=1)).isoformat() if export_end else None
        )
        
        st.download_button(
            label="📥 Download CSV",
            data=csv_data,
            file_name=f"error_diary_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv",
            type="primary"
        )
    else:
        st.info("No errors to export in the selected date range.")


# ============== Learning Mode Page ==============

elif page == "📚 Learning Mode":
    st.title("📚 Learning Mode")
    st.markdown("Learn from your mistakes and improve your coding skills!")
    
    # Get error frequency for learning tips
    frequency = analytics.get_error_frequency()
    
    if not frequency:
        st.info("🎓 Start by running some scripts to capture errors. Learning tips will appear based on your error patterns!")
    else:
        # Most repeated errors with tips
        st.subheader("🎯 Your Most Common Errors")
        
        sorted_errors = sorted(frequency.items(), key=lambda x: x[1], reverse=True)
        
        for error_type, count in sorted_errors[:5]:
            icon = utils.get_error_icon(error_type)
            
            with st.expander(f"{icon} {error_type} ({count} occurrences)", expanded=True):
                # Get explanation
                explanation = error_explainer.get_error_explanation(error_type)
                
                col1, col2 = st.columns([2, 1])
                
                with col1:
                    st.markdown("**📖 What is this error?**")
                    st.markdown(explanation.get("explanation", "No explanation available."))
                    
                    st.markdown("**❓ Common Causes:**")
                    for cause in explanation.get("common_causes", [])[:3]:
                        st.markdown(f"• {cause}")
                
                with col2:
                    st.markdown("**🔧 How to Prevent:**")
                    for fix in explanation.get("fix_suggestions", [])[:3]:
                        st.markdown(f"• {fix}")
                
                # Learning tip based on occurrence count
                tip = utils.get_learning_tip(error_type, count)
                st.success(tip)
                
                # Show example if available
                if "example" in explanation:
                    with st.expander("📝 Code Example"):
                        st.code(explanation["example"], language="python")
        
        st.markdown("---")
        
        # Progress tracking
        st.subheader("📈 Your Progress")
        
        col1, col2, col3 = st.columns(3)
        
        summary = analytics.get_analytics_summary()
        
        with col1:
            st.metric(
                "Total Errors Logged",
                summary["total_errors"],
                help="Every error is a learning opportunity!"
            )
        
        with col2:
            st.metric(
                "Error Types Encountered",
                summary["unique_error_types"],
                help="Variety of errors you've learned about"
            )
        
        with col3:
            # Calculate a simple "learning score"
            if summary["total_errors"] > 0:
                diversity = summary["unique_error_types"] / max(summary["total_errors"], 1)
                score = min(100, int(diversity * 200) + summary["unique_error_types"] * 5)
            else:
                score = 0
            
            st.metric(
                "Learning Score",
                f"{score}/100",
                help="Based on error variety and learning progress"
            )
        
        st.markdown("---")
        
        # Tips section
        st.subheader("💡 General Tips for Better Coding")
        
        tips = [
            "🧪 **Write tests first**: Test-Driven Development (TDD) helps catch errors early.",
            "📝 **Use type hints**: They help catch type-related errors before runtime.",
            "🔍 **Read error messages carefully**: Python's error messages are informative!",
            "🐛 **Use a debugger**: Step through code to understand what's happening.",
            "📚 **Keep learning**: Every error is an opportunity to learn something new!"
        ]
        
        for tip in tips:
            st.markdown(tip)


# ============== Footer ==============

st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #888; padding: 20px;'>
        <p>🔍 <strong>Smart Error Diary</strong> v1.0</p>
        <p>Built with Streamlit • Made for developers who learn from their mistakes</p>
    </div>
    """,
    unsafe_allow_html=True
)
