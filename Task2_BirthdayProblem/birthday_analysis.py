if __package__:
    from .birthday_exact import prob_shared
    from .birthday_simulation import generate_simulation_results
else:
    from birthday_exact import prob_shared
    from birthday_simulation import generate_simulation_results
import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.drawing.image import Image

def analyse_results(results):
    if len(results) == 0:
        raise ValueError("Results cannot be empty")

    if any(result not in (0, 1) for result in results):
        raise ValueError("Results must contain only 0 or 1")

    total_trials = len(results)
    shared_count = sum(results)
    no_shared_count = total_trials - shared_count
    estimated_probability = shared_count / total_trials

    return {
        "total_trials": total_trials,
        "shared_count": shared_count,
        "no_shared_count": no_shared_count,
        "estimated_probability": estimated_probability
    }

def compare_probabilities(estimated_probability, group_size=23):
    exact_probability = prob_shared(group_size)

    absolute_error = abs(
        estimated_probability - exact_probability
    )

    percentage_error = (
        absolute_error / exact_probability
    ) * 100 if exact_probability != 0 else None

    return {
        "exact_probability": exact_probability,
        "estimated_probability": estimated_probability,
        "absolute_error": absolute_error,
        "percentage_error": percentage_error
    }

def export_to_excel(results, analysis, comparison):
    output_folder = Path(__file__).resolve().parent / "results"
    output_folder.mkdir(exist_ok=True)

    output_file = output_folder / "birthday_simulation_results.xlsx"

    trial_table = pd.DataFrame({
        "Trial": range(1, len(results) + 1),
        "Shared Birthday": results
    })

    frequency_table = pd.DataFrame({
        "Outcome": ["Shared Birthday", "No Shared Birthday"],
        "Frequency": [
            analysis["shared_count"],
            analysis["no_shared_count"]
        ]
    })

    comparison_table = pd.DataFrame([comparison])

    with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
        trial_table.to_excel(
            writer, sheet_name="Simulation Results", index=False
        )

        frequency_table.to_excel(
            writer, sheet_name="Frequency Analysis", index=False
        )

        comparison_table.to_excel(
            writer, sheet_name="Probability Comparison", index=False
        )

    print(f"\nExcel file saved: {output_file}")

def create_charts(analysis, comparison):
    output_folder = Path(__file__).resolve().parent / "results"
    output_folder.mkdir(exist_ok=True)

    outcomes = ["Shared Birthday", "No Shared Birthday"]

    frequencies = [
        analysis["shared_count"],
        analysis["no_shared_count"]
    ]

    plt.figure(figsize=(8, 5))
    plt.bar(outcomes, frequencies, color=["steelblue", "orange"])

    plt.title("Birthday Outcome Frequency - Simulation Results")
    plt.xlabel("Birthday Outcome")
    plt.ylabel("Number of Trials")
    plt.tight_layout()

    plt.savefig(
        output_folder / "frequency_chart.png",
        dpi=300
    )

    plt.close()

        # Probability comparison chart
    labels = ["Exact Probability", "Estimated Probability"]

    probabilities = [
        comparison["exact_probability"] * 100,
        comparison["estimated_probability"] * 100
    ]

    plt.figure(figsize=(8, 5))

    bars = plt.bar(
        labels,
        probabilities,
        color=["steelblue", "orange"]
    )

    plt.bar_label(bars, fmt="%.2f%%", padding=3)

    plt.title("Birthday Probability Comparison - Simulation Results")
    plt.ylabel("Probability (%)")
    plt.ylim(0, 100)
    plt.tight_layout()

    plt.savefig(
        output_folder / "probability_comparison.png",
        dpi=300
    )

    plt.close()

        # Birthday probability threshold graph
    group_sizes = list(range(1, 51))

    exact_probabilities = [
        prob_shared(n) * 100 for n in group_sizes
    ]

    plt.figure(figsize=(10, 6))

    plt.plot(
        group_sizes,
        exact_probabilities,
        color="steelblue",
        label="Exact Probability"
    )

    plt.axhline(
        y=50,
        color="red",
        linestyle="--",
        label="50% Threshold"
    )

    plt.axvline(
        x=23,
        color="green",
        linestyle="--",
        label="23 People"
    )

    plt.scatter(
        23,
        prob_shared(23) * 100,
        color="green",
        zorder=5
    )

    plt.title("Birthday Probability by Group Size")
    plt.xlabel("Number of People")
    plt.ylabel("Probability (%)")
    plt.ylim(0, 100)
    plt.xlim(1, 50)
    plt.grid(alpha=0.3)
    plt.legend()
    plt.tight_layout()

    plt.savefig(
        output_folder / "birthday_threshold.png",
        dpi=300
    )

    plt.close()

def format_excel():
    output_folder = Path(__file__).resolve().parent / "results"
    output_file = output_folder / "birthday_simulation_results.xlsx"

    workbook = load_workbook(output_file)

    for sheet in workbook.worksheets:

        # Format table headings
        for cell in sheet[1]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill(
                fill_type="solid",
                fgColor="1F4E78"
            )
            cell.alignment = Alignment(horizontal="center")

        # Automatically adjust column widths
        for column in sheet.columns:
            max_length = max(
                len(str(cell.value or ""))
                for cell in column
            )

            column_letter = column[0].column_letter
            sheet.column_dimensions[column_letter].width = max_length + 5

        # Freeze the header row
        sheet.freeze_panes = "A2"

        # Identify actual simulation data
        sheet["F1"] = "ACTUAL SIMULATION DATA"
        sheet["F1"].font = Font(bold=True, color="C00000")

    # Format probability values
    comparison_sheet = workbook["Probability Comparison"]

    comparison_sheet["A2"].number_format = "0.00%"
    comparison_sheet["B2"].number_format = "0.00%"
    comparison_sheet["C2"].number_format = "0.000000"
    comparison_sheet["D2"].number_format = '0.00"%"'

  
    # Create a worksheet for statistical graphs
    chart_sheet = workbook.create_sheet("Charts")

    chart_sheet["A1"] = "TASK 2 - BIRTHDAY PROBLEM"
    chart_sheet["A1"].font = Font(
        bold=True, size=18, color="1F4E78"
    )

    chart_sheet["A2"] = "Statistical Analysis and Visualization"

    chart_sheet["A3"] = "First two graphs use actual results from 500 simulation trials."
    chart_sheet["A3"].font = Font(
        bold=True, color="C00000"
    )

    # Insert frequency graph
    frequency_image = Image(
        output_folder / "frequency_chart.png"
    )
    frequency_image.width = 720
    frequency_image.height = 450
    chart_sheet.add_image(frequency_image, "A5")

    # Insert probability comparison graph
    comparison_image = Image(
        output_folder / "probability_comparison.png"
    )
    comparison_image.width = 720
    comparison_image.height = 450
    chart_sheet.add_image(comparison_image, "A30")

    # Insert theoretical threshold graph
    threshold_image = Image(
        output_folder / "birthday_threshold.png"
    )
    threshold_image.width = 750
    threshold_image.height = 450
    chart_sheet.add_image(threshold_image, "A55")

    chart_sheet.sheet_view.showGridLines = False
    
    workbook.save(output_file)

    print("\nExcel formatting completed successfully.")    

if __name__ == "__main__":
    # Generate actual results from 500 birthday simulation trials
    simulation_results = generate_simulation_results()

    analysis = analyse_results(simulation_results)
    for key, value in analysis.items():
        print(f"{key}: {value}")

    comparison = compare_probabilities(
        analysis["estimated_probability"]
    )

    print("\nProbability Comparison:")

    for key, value in comparison.items():
        print(f"{key}: {value}")

    export_to_excel(simulation_results, analysis, comparison)
    create_charts(analysis, comparison)
    format_excel()