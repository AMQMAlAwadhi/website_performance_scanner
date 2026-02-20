import json
import os

import plotly.graph_objects as go
from plotly.subplots import make_subplots


def generate_comparison_report():
    """
    Reads performance data from JSON files for Bubble, MERN Stack, and Outsystems,
    and generates an HTML report with comparative charts for load time and memory usage.
    """
    platforms = ["Bubble", "MERN Stack", "Outsystems"]
    data = {}

    for platform in platforms:
        # Construct the path to the performance_reports directory
        # This is a bit brittle, assumes a certain directory structure.
        # A better approach might be to have the user provide the paths.
        dir_path = os.path.join("performance_reports", platform)

        # Find the json file in the directory
        json_file = None
        for f in os.listdir(dir_path):
            if f.endswith(".json"):
                json_file = os.path.join(dir_path, f)
                break

        if not json_file:
            print(f"Warning: No JSON file found for {platform}. Skipping.")
            continue

        with open(json_file, "r") as f:
            report_data = json.load(f)
            if "scenarios" in report_data and report_data["scenarios"]:
                data[platform] = report_data["scenarios"]
            else:
                print(f"Warning: No scenario data found for {platform}. Skipping.")

    if len(data) < 2:
        print("Error: Not enough data to generate a comparison report.")
        return

    # Extract data for charts
    scenarios = sorted(list(set(s["name"] for p_data in data.values() for s in p_data)))

    load_time_data = {platform: [] for platform in data.keys()}
    memory_usage_data = {platform: [] for platform in data.keys()}

    for scenario_name in scenarios:
        for platform in data.keys():
            scenario_data = next(
                (s for s in data[platform] if s["name"] == scenario_name), None
            )
            if scenario_data:
                load_time_data[platform].append(scenario_data.get("load_time_ms", 0))
                memory_usage_data[platform].append(
                    scenario_data.get("memory_peak_mb", 0)
                )
            else:
                load_time_data[platform].append(0)
                memory_usage_data[platform].append(0)

    # Create charts
    fig = make_subplots(
        rows=2,
        cols=1,
        subplot_titles=("Load Time Comparison (ms)", "Memory Usage Comparison (MB)"),
        vertical_spacing=0.15,
    )

    # Load Time Chart
    for platform in data.keys():
        fig.add_trace(
            go.Bar(
                name=platform,
                x=scenarios,
                y=load_time_data[platform],
                hovertemplate="<b>%{x}</b><br>"
                + platform
                + ": %{y:.2f} ms<extra></extra>",
            ),
            row=1,
            col=1,
        )

    # Memory Usage Chart
    for platform in data.keys():
        fig.add_trace(
            go.Bar(
                name=platform,
                x=scenarios,
                y=memory_usage_data[platform],
                showlegend=False,  # Avoid duplicate legend entries
                hovertemplate="<b>%{x}</b><br>"
                + platform
                + ": %{y:.2f} MB<extra></extra>",
            ),
            row=2,
            col=1,
        )

    fig.update_layout(
        title_text="Performance Comparison Report",
        height=1000,
        barmode="group",
        legend_title_text="Platforms",
        xaxis_tickangle=-45,
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="black"),  # Changed from white to black for better readability
    )

    fig.update_yaxes(title_text="Time (ms)", row=1, col=1)
    fig.update_yaxes(title_text="Memory (MB)", row=2, col=1)

    # Write to HTML file
    report_path = "performance_comparison_report.html"
    fig.write_html(report_path)
    print(f"Successfully generated report: {report_path}")


if __name__ == "__main__":
    generate_comparison_report()
