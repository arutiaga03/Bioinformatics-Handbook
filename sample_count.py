while True:
    try:
        sample_count  = int(input("How many samples in the batch?\n"))
    except ValueError:
        print("Please enter a whole number!")
        continue
    if sample_count > 0:
        break
    print("Enter a count greater than 0!")
tubes_in_sample = 2
tubes_to_label = sample_count * tubes_in_sample
print(f"tubes to label = {tubes_to_label}")