import random

GROUP_SIZE = 23
TOTAL_TRIALS = 500
DAYS_IN_YEAR = 365

#Generate random birthdays for one group
def generate_birthdays(group_size=GROUP_SIZE):
    birthdays = []

    for person in range(group_size):
        birthday = random.randint(1, DAYS_IN_YEAR)
        birthdays.append(birthday)

    return birthdays

#Checking shared birthdays
def has_shared_birthday(birthdays):
    return len(birthdays) != len(set(birthdays))
def generate_simulation_results(group_size=GROUP_SIZE, trials=TOTAL_TRIALS):
    results = []

    for trial in range(trials):
        birthdays = generate_birthdays(group_size)
        results.append(int(has_shared_birthday(birthdays)))

    return results


# Run birthday simulation
def run_simulation():
    results = generate_simulation_results()
    shared_groups = sum(results)
    estimated_probability = shared_groups / TOTAL_TRIALS

    print("Birthday Problem Simulation")
    print("---------------------------")
    print("Group size:", GROUP_SIZE)
    print("Total trials:", TOTAL_TRIALS)
    print("Groups with shared birthdays:", shared_groups)
    print("Groups without shared birthdays:", TOTAL_TRIALS - shared_groups)
    print("Estimated probability:", round(estimated_probability, 4))

if __name__ == "__main__":
    run_simulation()
