DAYS_IN_YEAR = 365
THRESHOLD = 0.50

def calculate_probability(group_size):

    probability_different = 1.0

    for i in range(group_size):
        probability_different *= (DAYS_IN_YEAR - i) / DAYS_IN_YEAR

    probability_shared = 1 - probability_different

    return probability_shared


import random

def simulate_probability(group_size, trials=100000):

    shared_groups = 0

    for trial in range(trials):

        birthdays = []

        for person in range(group_size):

            birthday = random.randint(1, DAYS_IN_YEAR)

            birthdays.append(birthday)

        if len(birthdays) != len(set(birthdays)):

            shared_groups += 1

    return shared_groups / trials



def find_threshold():

    for group_size in range(1, DAYS_IN_YEAR + 1):

        probability = calculate_probability(group_size)

        if probability > THRESHOLD:

            return group_size, probability



if __name__ == "__main__":

    threshold_size, threshold_probability = find_threshold()

    print("BIRTHDAY PROBLEM - THRESHOLD DETECTION")
    

    print("Required probability:", THRESHOLD * 100, "%")

    print("Minimum group size:", threshold_size)

    print("Probability at threshold:",
          round(threshold_probability * 100, 2), "%")

    print("\nProbability comparison:")

    print("\nEXACT VS SIMULATED PROBABILITY")

    for n in range(threshold_size - 3, threshold_size + 3):

        exact_probability = calculate_probability(n)

        simulated_probability = simulate_probability(n)

        print("\nPeople:", n)

        print("Exact probability:",
          round(exact_probability * 100, 2), "%")

        print("Simulated probability:",
          round(simulated_probability * 100, 2), "%")