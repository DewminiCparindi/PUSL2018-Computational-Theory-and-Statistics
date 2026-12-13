import random

GROUP_SIZE = 23
TOTAL_TRIALS = 500
DAYS_IN_YEAR = 365

#Generate random birthdays for one group
def generate_birthdays():
    birthdays = []

    for person in range(GROUP_SIZE):
        birthday = random.randint(1, DAYS_IN_YEAR)
        birthdays.append(birthday)

    return birthdays

#Checking shared birthdays
def has_shared_birthday(birthdays):
    return len(birthdays) != len(set(birthdays))

#Run birthday simulation
def run_simulation():
    shared_groups = 0

    for trial in range(TOTAL_TRIALS):
        birthdays = generate_birthdays()

        if has_shared_birthday(birthdays):
            shared_groups += 1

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
