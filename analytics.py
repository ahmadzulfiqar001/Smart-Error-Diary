"""
Analytics Module - Smart Error Diary
Provides analytics calculations and chart generation for error data.
"""

import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
from collections import Counter

import database


def get_error_frequency() -> Dict[str, int]:
    """
    Get the count of each error type.
    Returns a dictionary mapping error type to count.
    """
    errors = database.get_all_errors()
    error_types = [e["error_type"] for e in errors]
    return dict(Counter(error_types))


def get_error_trends(days: int = 30) -> Dict[str, List]:
    """
    Get error counts per day for the specified number of days.
    Returns a dictionary with 'dates' and 'counts' lists.
    """
    errors = database.get_all_errors()
    
    # Parse timestamps and filter by date range
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)
    
    date_counts = Counter()
    
    for error in errors:
        try:
            error_date = datetime.fromisoformat(error["timestamp"]).date()
            if start_date.date() <= error_date <= end_date.date():
                date_counts[error_date] += 1
        except:
            continue
    
    # Create complete date range
    dates = []
    counts = []
    current_date = start_date.date()
    
    while current_date <= end_date.date():
        dates.append(current_date.strftime("%Y-%m-%d"))
        counts.append(date_counts.get(current_date, 0))
        current_date += timedelta(days=1)
    
    return {"dates": dates, "counts": counts}


def get_most_repeated_error() -> Optional[Dict]:
    """
    Get the most frequently occurring error.
    Returns error info with count, or None if no errors exist.
    """
    frequency = get_error_frequency()
    
    if not frequency:
        return None
    
    most_common = max(frequency.items(), key=lambda x: x[1])
    
    return {
        "error_type": most_common[0],
        "count": most_common[1]
    }


def get_project_stats() -> Dict[str, Dict]:
    """
    Get error statistics per project.
    Returns a dictionary mapping project name to stats.
    """
    errors = database.get_all_errors()
    
    project_stats = {}
    
    for error in errors:
        project = error.get("project_name", "Default")
        
        if project not in project_stats:
            project_stats[project] = {
                "total_errors": 0,
                "error_types": Counter(),
                "recent_error": None
            }
        
        project_stats[project]["total_errors"] += 1
        project_stats[project]["error_types"][error["error_type"]] += 1
        
        # Track most recent error
        if project_stats[project]["recent_error"] is None:
            project_stats[project]["recent_error"] = error["timestamp"]
        else:
            if error["timestamp"] > project_stats[project]["recent_error"]:
                project_stats[project]["recent_error"] = error["timestamp"]
    
    return project_stats


def get_recent_error_count(days: int = 7) -> int:
    """Get the count of errors in the last N days."""
    errors = database.get_all_errors()
    cutoff = datetime.now() - timedelta(days=days)
    
    count = 0
    for error in errors:
        try:
            error_date = datetime.fromisoformat(error["timestamp"])
            if error_date >= cutoff:
                count += 1
        except:
            continue
    
    return count


def get_top_errors(n: int = 5) -> List[Tuple[str, int]]:
    """Get the top N most frequent error types."""
    frequency = get_error_frequency()
    sorted_errors = sorted(frequency.items(), key=lambda x: x[1], reverse=True)
    return sorted_errors[:n]


# ============== Chart Generation Functions ==============

def create_error_frequency_chart() -> go.Figure:
    """
    Create a bar chart showing error frequency by type.
    """
    frequency = get_error_frequency()
    
    if not frequency:
        # Return empty chart with message
        fig = go.Figure()
        fig.add_annotation(
            text="No errors recorded yet",
            xref="paper", yref="paper",
            x=0.5, y=0.5, showarrow=False,
            font=dict(size=20, color="#888")
        )
        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )
        return fig
    
    # Sort by count
    sorted_items = sorted(frequency.items(), key=lambda x: x[1], reverse=True)
    error_types = [item[0] for item in sorted_items]
    counts = [item[1] for item in sorted_items]
    
    # Create gradient colors
    colors = px.colors.sequential.Reds[::-1][:len(error_types)]
    if len(error_types) > len(colors):
        colors = colors * ((len(error_types) // len(colors)) + 1)
    colors = colors[:len(error_types)]
    
    fig = go.Figure(data=[
        go.Bar(
            x=error_types,
            y=counts,
            marker_color=colors,
            marker_line_color='rgba(255,107,107,0.8)',
            marker_line_width=1,
            text=counts,
            textposition='outside',
            hovertemplate="<b>%{x}</b><br>Count: %{y}<extra></extra>"
        )
    ])
    
    fig.update_layout(
        title=dict(
            text="Error Frequency by Type",
            font=dict(size=18, color="#FAFAFA")
        ),
        xaxis_title="Error Type",
        yaxis_title="Count",
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(tickangle=-45),
        margin=dict(l=50, r=50, t=80, b=100),
        hoverlabel=dict(bgcolor="#1E2129", font_size=14)
    )
    
    return fig


def create_error_trend_chart(days: int = 30) -> go.Figure:
    """
    Create a line chart showing error trends over time.
    """
    trends = get_error_trends(days)
    
    if not any(trends["counts"]):
        # Return empty chart with message
        fig = go.Figure()
        fig.add_annotation(
            text="No error trends to display",
            xref="paper", yref="paper",
            x=0.5, y=0.5, showarrow=False,
            font=dict(size=20, color="#888")
        )
        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )
        return fig
    
    fig = go.Figure()
    
    # Add area fill
    fig.add_trace(go.Scatter(
        x=trends["dates"],
        y=trends["counts"],
        fill='tozeroy',
        fillcolor='rgba(255,107,107,0.2)',
        line=dict(color='#FF6B6B', width=3),
        mode='lines+markers',
        marker=dict(size=8, color='#FF6B6B'),
        hovertemplate="<b>%{x}</b><br>Errors: %{y}<extra></extra>"
    ))
    
    fig.update_layout(
        title=dict(
            text=f"Error Trends (Last {days} Days)",
            font=dict(size=18, color="#FAFAFA")
        ),
        xaxis_title="Date",
        yaxis_title="Error Count",
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(
            tickangle=-45,
            nticks=min(len(trends["dates"]), 15)
        ),
        margin=dict(l=50, r=50, t=80, b=100),
        hoverlabel=dict(bgcolor="#1E2129", font_size=14)
    )
    
    return fig


def create_error_distribution_chart() -> go.Figure:
    """
    Create a pie chart showing error distribution.
    """
    frequency = get_error_frequency()
    
    if not frequency:
        fig = go.Figure()
        fig.add_annotation(
            text="No errors to display",
            xref="paper", yref="paper",
            x=0.5, y=0.5, showarrow=False,
            font=dict(size=20, color="#888")
        )
        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )
        return fig
    
    labels = list(frequency.keys())
    values = list(frequency.values())
    
    # Custom color palette
    colors = [
        '#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', 
        '#FFEAA7', '#DDA0DD', '#98D8C8', '#F7DC6F',
        '#BB8FCE', '#85C1E9', '#F8B500', '#00CED1'
    ]
    
    fig = go.Figure(data=[
        go.Pie(
            labels=labels,
            values=values,
            hole=0.4,
            marker_colors=colors[:len(labels)],
            textinfo='label+percent',
            textfont=dict(size=12, color='#FAFAFA'),
            hovertemplate="<b>%{label}</b><br>Count: %{value}<br>%{percent}<extra></extra>"
        )
    ])
    
    fig.update_layout(
        title=dict(
            text="Error Distribution",
            font=dict(size=18, color="#FAFAFA")
        ),
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=50, r=50, t=80, b=50),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=-0.2,
            xanchor="center",
            x=0.5
        ),
        hoverlabel=dict(bgcolor="#1E2129", font_size=14)
    )
    
    return fig


def create_project_comparison_chart() -> go.Figure:
    """
    Create a bar chart comparing errors across projects.
    """
    project_stats = get_project_stats()
    
    if not project_stats:
        fig = go.Figure()
        fig.add_annotation(
            text="No project data available",
            xref="paper", yref="paper",
            x=0.5, y=0.5, showarrow=False,
            font=dict(size=20, color="#888")
        )
        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )
        return fig
    
    projects = list(project_stats.keys())
    counts = [stats["total_errors"] for stats in project_stats.values()]
    
    colors = ['#4ECDC4', '#45B7D1', '#FF6B6B', '#96CEB4', '#FFEAA7']
    
    fig = go.Figure(data=[
        go.Bar(
            x=projects,
            y=counts,
            marker_color=colors[:len(projects)],
            text=counts,
            textposition='outside',
            hovertemplate="<b>%{x}</b><br>Total Errors: %{y}<extra></extra>"
        )
    ])
    
    fig.update_layout(
        title=dict(
            text="Errors by Project",
            font=dict(size=18, color="#FAFAFA")
        ),
        xaxis_title="Project",
        yaxis_title="Total Errors",
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=50, r=50, t=80, b=80),
        hoverlabel=dict(bgcolor="#1E2129", font_size=14)
    )
    
    return fig


def create_weekly_heatmap() -> go.Figure:
    """
    Create a heatmap showing error frequency by day of week and hour.
    """
    errors = database.get_all_errors()
    
    if not errors:
        fig = go.Figure()
        fig.add_annotation(
            text="No data for heatmap",
            xref="paper", yref="paper",
            x=0.5, y=0.5, showarrow=False,
            font=dict(size=20, color="#888")
        )
        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )
        return fig
    
    # Initialize heatmap data
    days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    hours = list(range(24))
    heatmap_data = [[0 for _ in hours] for _ in days]
    
    for error in errors:
        try:
            dt = datetime.fromisoformat(error["timestamp"])
            day_idx = dt.weekday()
            hour = dt.hour
            heatmap_data[day_idx][hour] += 1
        except:
            continue
    
    fig = go.Figure(data=go.Heatmap(
        z=heatmap_data,
        x=[f"{h}:00" for h in hours],
        y=days,
        colorscale='Reds',
        hovertemplate="Day: %{y}<br>Hour: %{x}<br>Errors: %{z}<extra></extra>"
    ))
    
    fig.update_layout(
        title=dict(
            text="Error Frequency Heatmap (Day × Hour)",
            font=dict(size=18, color="#FAFAFA")
        ),
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=100, r=50, t=80, b=80),
        hoverlabel=dict(bgcolor="#1E2129", font_size=14)
    )
    
    return fig


def get_analytics_summary() -> Dict:
    """
    Get a summary of all analytics data.
    """
    return {
        "total_errors": database.get_error_count(),
        "recent_errors_7d": get_recent_error_count(7),
        "recent_errors_30d": get_recent_error_count(30),
        "most_repeated": get_most_repeated_error(),
        "top_5_errors": get_top_errors(5),
        "unique_error_types": len(get_error_frequency()),
        "unique_projects": len(get_project_stats())
    }
