import csv
import math
from pathlib import Path

# Import existing group members' functions
if __package__:
    from .monte_carlo_engine import simulate_arrows
    from .probability import analyse_simulation
else:
    from monte_carlo_engine import simulate_arrows
    from probability import analyse_simulation


# Simulation settings
RADIUS = 0.5
SAMPLE_SIZES = [1000, 10000, 100000, 1000000]
REPETITIONS = 10


def run_smaller_bullseye(n):
    hits, misses = simulate_arrows(n, RADIUS)
    results = analyse_simulation(hits, misses, RADIUS)
    return results


def main():
    all_results = []

    print("=" * 65)
    print("MEMBER 4 - SMALLER BULLSEYE SIMULATION")
    print("=" * 65)

    print(f"Target radius: {RADIUS} m")
    print(f"Theoretical probability: {math.pi / 16:.8f}")
    print(f"Actual Pi: {math.pi:.8f}")

    for n in SAMPLE_SIZES:
        print(f"\nSample size: {n:,}")
        print("-" * 65)

        for repetition in range(1, REPETITIONS + 1):
            results = run_smaller_bullseye(n)

            row = {
                "sample_size": n,
                "repetition": repetition,
                "radius": RADIUS,
                "hits": results["hits"],
                "misses": results["misses"],
                "theoretical_probability":
                    results["theoretical_probability"],
                "simulated_probability":
                    results["simulated_probability"],
                "estimated_pi": results["estimated_pi"],
                "actual_pi": math.pi,
                "absolute_error": results["absolute_error"],
                "percentage_error": results["percentage_error"]
            }

            all_results.append(row)

            print(
                f"Run {repetition:02d} | "
                f"Hits: {results['hits']:7d} | "
                f"Misses: {results['misses']:7d} | "
                f"Pi: {results['estimated_pi']:.6f}"
            )

    # Save results without overwriting other members' files
    results_folder = Path(__file__).resolve().parent / "results"
    results_folder.mkdir(exist_ok=True)

    output_file = results_folder / "Smaller_Bullseye_Experiments.csv"

    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=list(all_results[0].keys())
        )
        writer.writeheader()
        writer.writerows(all_results)

    print("\n" + "=" * 65)
    print("Simulation completed successfully.")
    print(f"Total experiments: {len(all_results)}")
    print(f"Results saved to: {output_file}")
    print("=" * 65)


if __name__ == "__main__":
    main()