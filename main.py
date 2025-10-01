import random


def get_coordinates():
    incorrect_lat = True
    incorrect_long = True

    user_choice = int(input("Would you like to enter the coordinates manually, or generate them randomly? Press '1' for "
                        "manual and '2' for random: "))

    if user_choice == 1:
        while incorrect_lat:
            latitude = int(input("Enter a number between -90 and 90: "))
            if latitude in range(-90, 91):
                incorrect_lat = False

        while incorrect_long:
            longitude = int(input("Enter a number between -180 and 180: "))
            if longitude in range(-180, 181):
                incorrect_long = False
        print(latitude, longitude)

    elif user_choice == 2:
        latitude = random.randint(-90, 90)
        longitude = random.randint(-180, 180)
        print(latitude, longitude)
    else:
        print("That was not a '1' or a '2'.")


get_coordinates()




