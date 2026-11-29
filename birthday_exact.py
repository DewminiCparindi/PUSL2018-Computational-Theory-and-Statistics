def prob_shared(n):
    all_different = 1
    for i in range(n):
        all_different *= (365 - i) / 365   # person i+1 avoids the earlier birthdays
    return 1 - all_different

print(prob_shared(23))

