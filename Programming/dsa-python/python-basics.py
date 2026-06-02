print("""Welcome to the guessing game""")
print("Select a number between 1-10: ")

divisable_by_2 = input("Is your number fully divisable by 2? (y/n): ")

if divisable_by_2 == "y":
    print("Divide the number by 2")
    further_divisible = input(
        "Can u furthermore divide it fully by 2 without any remainder? (y/n): "
    )
    if further_divisible == "y":
        quotient_even = int(input("Divide the number by 2 and write the quotient: "))
        if quotient_even == 0:
            print("Your number is 0!!")
        elif quotient_even == 2:
            print("Your number is 8!!")
        elif quotient_even == 1:
            print("Your number is 4")
    elif further_divisible == "n":
        quotient_even_2 = int(input("Divide the number by 2 and write the quotient: "))
        number_even = (quotient_even_2 * 4) + 2
        print(f"Your number is {number_even}")
elif divisable_by_2 == "n":
    quotient = int(input("divide the number by 2 and write the quotient: "))
    number_odd = (quotient * 2) + 1
    print(f"Your number is {number_odd}")
