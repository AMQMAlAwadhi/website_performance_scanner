import json
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os
import pandas as pd


def generate_advanced_report():
    """
    Generates an advanced performance comparison report for the four platforms.
    """
    platforms = ["Bubble", "MERN Stack", "Outsystems", "Airtable"]
    data = {}
    overall_scores = {}

    # --- Data Loading ---
    for platform in platforms:
        dir_path = os.path.join("performance_reports", platform)
        json_file = None
        if os.path.exists(dir_path):
            for f in os.listdir(dir_path):
                if f.endswith(".json"):
                    json_file = os.path.join(dir_path, f)
                    break

        if json_file:
            with open(json_file, "r") as f:
                report_data = json.load(f)
                if "scenarios" in report_data and report_data["scenarios"]:
                    data[platform] = report_data["scenarios"]
                    overall_scores[platform] = report_data["metadata"].get(
                        "overall_score", 0
                    )
                else:
                    # Handle cases with no scenarios (like Airtable)
                    data[platform] = []
                    overall_scores[platform] = 0
        else:
            print(f"Warning: No JSON file found for {platform}. Skipping.")

    # --- Chart Data Preparation ---
    all_scenarios = sorted(
        list(set(s["name"] for p_data in data.values() for s in p_data))
    )

    chart_data = {
        "load_time": {platform: [] for platform in platforms},
        "memory_usage": {platform: [] for platform in platforms},
        "scenario_scores": {platform: [] for platform in platforms},
    }

    for scenario_name in all_scenarios:
        for platform in platforms:
            s_data = next(
                (s for s in data.get(platform, []) if s["name"] == scenario_name), None
            )
            chart_data["load_time"][platform].append(
                s_data.get("load_time_ms", 0) if s_data else 0
            )
            chart_data["memory_usage"][platform].append(
                s_data.get("memory_peak_mb", 0) if s_data else 0
            )
            chart_data["scenario_scores"][platform].append(
                s_data.get("overall_score", 0) if s_data else 0
            )

    # --- Report Generation ---
    fig = make_subplots(
        rows=3,
        cols=2,
        specs=[
            [{"type": "bar"}, {"type": "table"}],
            [{"type": "bar"}, {"type": "bar"}],
            [{"type": "scatter", "colspan": 1}, {"type": "polar", "colspan": 1}],
        ],
        subplot_titles=(
            "Overall Platform Score",
            "Statistical Summary",
            "Load Time by Scenario (ms)",
            "Peak Memory by Scenario (MB)",
            "Load Time vs. Memory Usage",
            "Scenario Performance Profile",
        ),
        vertical_spacing=0.15,
        horizontal_spacing=0.08,
    )

    # 1. Overall Scores Bar Chart
    fig.add_trace(
        go.Bar(
            x=list(overall_scores.keys()),
            y=list(overall_scores.values()),
            marker_color=["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728"],
        ),
        row=1,
        col=1,
    )

    # 2. Statistical Summary Table
    stats_data = []
    for p in platforms:
        if p in data:
            df = pd.DataFrame(data[p])
            if not df.empty:
                load_stats = df["load_time_ms"].describe()
                mem_stats = df["memory_peak_mb"].describe()
                stats_data.append(
                    [
                        f"<b>{p}</b>",
                        f"{load_stats['mean']:.2f}",
                        f"{df['load_time_ms'].median():.2f}",
                        f"{load_stats['std']:.2f}",
                        f"{mem_stats['mean']:.2f}",
                        f"{df['memory_peak_mb'].median():.2f}",
                        f"{mem_stats['std']:.2f}",
                    ]
                )
            else:
                stats_data.append([f"<b>{p}</b>"] + ["N/A"] * 6)
        else:
            stats_data.append([f"<b>{p}</b>"] + ["N/A"] * 6)

    fig.add_trace(
        go.Table(
            header=dict(
                values=[
                    "<b>Platform</b>",
                    "<b>Load Time (ms)</b>",
                    "<b>Memory (MB)</b>",
                ],
                align="center",
            ),
            cells=dict(
                values=[
                    [f"<b>{p}</b>" for p in platforms],
                    [
                        f"Mean: {d[1]}<br>Median: {d[2]}<br>Std: {d[3]}"
                        for d in stats_data
                    ],
                    [
                        f"Mean: {d[4]}<br>Median: {d[5]}<br>Std: {d[6]}"
                        for d in stats_data
                    ],
                ],
                align="center",
            ),
        ),
        row=1,
        col=2,
    )

    # 3. Load Time & Memory Bar Charts
    for i, platform in enumerate(platforms):
        fig.add_trace(
            go.Bar(name=platform, x=all_scenarios, y=chart_data["load_time"][platform]),
            row=2,
            col=1,
        )
        fig.add_trace(
            go.Bar(
                name=platform,
                x=all_scenarios,
                y=chart_data["memory_usage"][platform],
                showlegend=False,
            ),
            row=2,
            col=2,
        )

    # 4. Scatter Plot
    for platform in data.keys():
        df = pd.DataFrame(data[platform])
        if not df.empty:
            fig.add_trace(
                go.Scatter(
                    x=df["load_time_ms"],
                    y=df["memory_peak_mb"],
                    mode="markers",
                    name=platform,
                    text=df["name"],
                    hovertemplate="<b>%{text}</b><br>Load: %{x:.0f}ms<br>Memory: %{y:.2f}MB<extra></extra>",
                ),
                row=3,
                col=1,
            )

    # 5. Radar Chart
    for platform in data.keys():
        if platform != "Airtable":  # Exclude Airtable as it has no scores
            fig.add_trace(
                go.Scatterpolar(
                    r=chart_data["scenario_scores"][platform],
                    theta=all_scenarios,
                    fill="toself",
                    name=platform,
                ),
                row=3,
                col=2,
            )

    # --- Final Touches ---
    fig.update_layout(
        height=1600,
        title_text="<b>Advanced Performance Comparison Report</b>",
        title_x=0.5,
        barmode="group",
        legend_title_text="Platforms",
        xaxis_tickangle=-45,
        polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
    )
    fig.update_yaxes(title_text="Score", row=1, col=1)
    fig.update_yaxes(title_text="Time (ms)", row=2, col=1)
    fig.update_yaxes(title_text="Memory (MB)", row=2, col=2)
    fig.update_xaxes(title_text="Load Time (ms)", row=3, col=1)
    fig.update_yaxes(title_text="Memory (MB)", row=3, col=1)

    report_html = fig.to_html(full_html=False, include_plotlyjs="cdn")

    html_content = f"""
    <html>
    <head>
        <title>Advanced Performance Report</title>
        <style>
            body {{ font-family: sans-serif; background-color: #f4f4f4; color: #333; }}
            h1, h2 {{ text-align: center; color: #111; }}
            .container {{ max-width: 1400px; margin: auto; background: white; padding: 20px; border-radius: 8px; box-shadow: 0 0 10px rgba(0,0,0,0.1); }}
            .note {{ background: #fff3cd; border-left: 6px solid #ffeeba; margin: 20px 0; padding: 15px; border-radius: 4px; }}
        </style>
    </head>
    <body>
        <div class="container">
            {report_html}
            <div class="note">
                <h2>Notes on the Data</h2>
                <p><strong>Airtable Data:</strong> The performance scan for the 'Airtable' platform did not yield any metrics (Overall Score and all scenario data are zero). This is likely due to an issue during the data collection scan. While it is included in the charts for completeness, its values should be interpreted as 'data not available'.</p>
                <p><strong>Scrolling Performance:</strong> Data for continuous scrolling performance was not present in the source reports and is therefore not included in this analysis.</p>
            </div>
        </div>
    </body>
    </html>
    """

    report_path = "advanced_performance_report.html"
    with open(report_path, "w") as f:
        f.write(html_content)

    print(f"Successfully generated advanced report: {report_path}")


    print(f"Successfully generated advanced report: {report_path}")

if __name__ == "__main__":
    generate_advanced_report()
