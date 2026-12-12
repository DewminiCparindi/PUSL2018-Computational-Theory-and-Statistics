DAYS_IN_YEAR = 365
THRESHOLD = 0.50

def calculate_probability(group_size):

    probability_different = 1.0

    for i in range(group_size):
        probability_different *= (DAYS_IN_YEAR - i) / DAYS_IN_YEAR

    probability_shared = 1 - probability_different

    return probability_shared



def find_threshold():

    for group_size in range(1, DAYS_IN_YEAR + 1):

        probability = calculate_probability(group_size)

        if probability >= THRESHOLD:

            return group_size, probability



if __name__ == "__main__":

    threshold_size, threshold_probability = find_threshold()

    print("BIRTHDAY PROBLEM - THRESHOLD DETECTION")
    

    print("Required probability:", THRESHOLD * 100, "%")

    print("Minimum group size:", threshold_size)

    print("Probability at threshold:",
          round(threshold_probability * 100, 2), "%")

    print("\nProbability comparison:")

    for n in range(threshold_size - 3, threshold_size + 3):

        probability = calculate_probability(n)

        print("People:", n,
              "| Shared birthday probability:",
              round(probability * 100, 2), "%")