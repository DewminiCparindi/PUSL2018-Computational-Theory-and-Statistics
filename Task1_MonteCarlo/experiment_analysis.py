import csv
import os
import math
from statistics import mean, multimode

if __package__:
    from .monte_carlo_engine import simulate_arrows
    from .probability import estimate_pi
else:
    from monte_carlo_engine import simulate_arrows
    from probability import estimate_pi

SIMULATION_SIZES = [1000, 10000, 100000, 1000000]

REPETITIONS = 10

RADIUS = 1.0

ACTUAL_PI = math.pi

def run_experiments():

    results = []

    print("=" * 60)
    print("MONTE CARLO EXPERIMENT ANALYSIS")
    print("=" * 60)

    for n in SIMULATION_SIZES:

        print(f"\nRunning {REPETITIONS} experiments for N = {n:,}")

        for repetition in range(1, REPETITIONS + 1):

            hits, misses = simulate_arrows(n, RADIUS)

            estimated_pi = estimate_pi(hits, n, RADIUS)

            results.append({

                "Simulation Size": n,

                "Repetition": repetition,

                "Hits": hits,

                "Misses": misses,

                "Estimated Pi": estimated_pi

            })

            print(
                f"Run {repetition:02d}/{REPETITIONS} | "
                f"Hits: {hits:,} | "
                f"Misses: {misses:,} | "
                f"Estimated Pi: {estimated_pi:.6f}"
            )

    print("\nAll 40 experiments completed successfully.")

    return results

def calculate_summary(results):

    summary = []

    for n in SIMULATION_SIZES:

        raw_values = [

            row["Estimated Pi"]

            for row in results

            if row["Simulation Size"] == n

        ]

        average = mean(raw_values)

        mode_values = raw_values

        modes = multimode(mode_values)

        if len(modes) == len(mode_values):

            mode_result = "No mode"

        else:

            mode_result = ", ".join(
                map(str, modes)
            )

        absolute_error = abs(ACTUAL_PI - average)

        percentage_error = (
            absolute_error / ACTUAL_PI
        ) * 100

        summary.append({

            "Simulation Size": n,

            "Number of Repetitions": REPETITIONS,

            "Mean Estimated Pi": average,

            "Mode Estimated Pi": mode_result,

            "Actual Pi": ACTUAL_PI,

            "Absolute Error": absolute_error,

            "Percentage Error": percentage_error

        })

    return summary


def save_csv(results, summary, output_folder):

    experiment_file = os.path.join(
        output_folder,
        "Monte_Carlo_Experiments.csv"
    )

    summary_file = os.path.join(
        output_folder,
        "Monte_Carlo_Summary.csv"
    )

    with open(
        experiment_file,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )

        writer.writeheader()

        writer.writerows(results)

    with open(
        summary_file,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=summary[0].keys()
        )

        writer.writeheader()

        writer.writerows(summary)

    print("\nCSV files successfully created.")


def save_excel(results, summary, output_folder):

    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    from openpyxl.utils import get_column_letter

    workbook = Workbook()

    ws1 = workbook.active

    ws1.title = "All Experiments"

    experiment_headers = list(results[0].keys())

    ws1.append(experiment_headers)

    for row in results:

        ws1.append(list(row.values()))


    ws2 = workbook.create_sheet("Statistical Summary")

    summary_headers = list(summary[0].keys())

    ws2.append(summary_headers)

    for row in summary:

        ws2.append(list(row.values()))

    for sheet in [ws1, ws2]:

        sheet.freeze_panes = "A2"

        sheet.auto_filter.ref = sheet.dimensions

        for cell in sheet[1]:

            cell.font = Font(
                bold=True,
                color="FFFFFF"
            )

            cell.fill = PatternFill(
                "solid",
                fgColor="17365D"
            )

            cell.alignment = Alignment(
                horizontal="center",
                vertical="center"
            )

        for column in sheet.columns:

            max_length = max(
                len(str(cell.value or ""))
                for cell in column
            )

            column_letter = get_column_letter(
                column[0].column
            )

            sheet.column_dimensions[
                column_letter
            ].width = min(max_length + 4, 30)

    excel_file = os.path.join(
        output_folder,
        "Monte_Carlo_Experiment_Results.xlsx"
    )

    workbook.save(excel_file)

    print("Excel workbook saved successfully:", excel_file)

    return excel_file


def display_summary(summary):

    print("\n")
    print("=" * 75)
    print("MONTE CARLO EXPERIMENT SUMMARY")
    print("=" * 75)

    for row in summary:

        print("\nSimulation Size:", row["Simulation Size"])

        print(
            "Mean Estimated Pi:",
            f'{row["Mean Estimated Pi"]:.10f}'
        )

        print(
            "Mode Estimated Pi:",
            row["Mode Estimated Pi"]
        )

        print(
            "Absolute Error:",
            f'{row["Absolute Error"]:.10f}'
        )

        print(
            "Percentage Error:",
            f'{row["Percentage Error"]:.8f}%'
        )

    print("\n" + "=" * 75)


def main():

    script_folder = os.path.dirname(
        os.path.abspath(__file__)
    )

    output_folder = os.path.join(
        script_folder,
        "results"
    )

    os.makedirs(output_folder, exist_ok=True)

    results = run_experiments()

    expected_count = len(SIMULATION_SIZES) * REPETITIONS

    if len(results) != expected_count:

        raise RuntimeError(
            "Experiment count does not match requirements."
        )

    summary = calculate_summary(results)

    save_csv(results, summary, output_folder)

    save_excel(results, summary, output_folder)

    display_summary(summary)

    print("\nALL TASKS COMPLETED SUCCESSFULLY.")

    print("Total experiments:", len(results))

    print("Results folder:", output_folder)


if __name__ == "__main__":

    main()