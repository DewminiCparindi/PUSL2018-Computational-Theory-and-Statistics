import math

if __package__:
    from .monte_carlo_engine import simulate_arrows
else:
    from monte_carlo_engine import simulate_arrows





ACTUAL_PI = math.pi


SQUARE_AREA = 4



#Theoratical Hit Probabilty


def calculate_hit_probability(radius):

    if not 0 < radius <= 1:
        raise ValueError("Invalid target radius.")

    circle_area = math.pi * radius ** 2

    probability = circle_area / SQUARE_AREA

    return probability




#Simulated Hit Probability


def calculate_simulated_probability(hits, total_arrows):

    if total_arrows <= 0:
        raise ValueError("Total arrows must be positive.")

    if not 0 <= hits <= total_arrows:
        raise ValueError("Invalid number of hits.")

    return hits / total_arrows




#Pi Estimation


def estimate_pi(hits, total_arrows, radius):

    if total_arrows <= 0:
        raise ValueError("Total arrows must be positive.")

    if not 0 < radius <= 1:
        raise ValueError("Invalid target radius.")

    if not 0 <= hits <= total_arrows:
        raise ValueError("Invalid number of hits.")

    estimated_pi = (4 * hits) / (total_arrows * radius ** 2)

    return estimated_pi



# Absolute Error


def calculate_absolute_error(estimated_pi):

    return abs(ACTUAL_PI - estimated_pi)


#Percentage Error

def calculate_percentage_error(estimated_pi):

    absolute_error = calculate_absolute_error(estimated_pi)

    percentage_error = (absolute_error / ACTUAL_PI) * 100

    return percentage_error






#Compared Theoratical and Simulation Results


def compare_probabilities(hits, total_arrows, radius):

    theoretical = calculate_hit_probability(radius)

    simulated = calculate_simulated_probability(
        hits, total_arrows
    )

    difference = abs(theoretical - simulated)

    return theoretical, simulated, difference




#Complete Mathematical Analyse

def analyse_simulation(hits, misses, radius):

    total_arrows = hits + misses

    theoretical = calculate_hit_probability(radius)

    simulated = calculate_simulated_probability(
        hits, total_arrows
    )

    estimated_pi = estimate_pi(
        hits, total_arrows, radius
    )

    absolute_error = calculate_absolute_error(estimated_pi)

    percentage_error = calculate_percentage_error(estimated_pi)

    return {
        "total": total_arrows,
        "hits": hits,
        "misses": misses,
        "theoretical_probability": theoretical,
        "simulated_probability": simulated,
        "estimated_pi": estimated_pi,
        "absolute_error": absolute_error,
        "percentage_error": percentage_error
    }




#Display Results

def display_results(results, radius):

    print("\n****************")
    print("MEMBER 2 - PROBABILITY & PI ESTIMATION")
    print("****************")

    print("\nSIMULATION RESULTS")

    print("Target radius:", radius)
    print("Total arrows:", results["total"])
    print("Successful hits:", results["hits"])
    print("Unsuccessful shots:", results["misses"])

    print("\nPROBABILITY ANALYSIS")

    print(
        "Theoretical probability:",
        results["theoretical_probability"]
    )

    print(
        "Simulated probability:",
        results["simulated_probability"]
    )

    print("\nPI ESTIMATION")

    print("Estimated Pi:", results["estimated_pi"])
    print("Actual Pi:", ACTUAL_PI)

    print("\nERROR ANALYSIS")

    print("Absolute error:", results["absolute_error"])

    print(
        "Percentage error:",
        results["percentage_error"],
        "%"
    )

   

#Main Program

def main():

    total_arrows = 10000
    radius = 1.0

    hits, misses = simulate_arrows(
        total_arrows,
        radius
    )

    results = analyse_simulation(
        hits,
        misses,
        radius
    )

    display_results(results, radius)


if __name__ == "__main__":
    main()