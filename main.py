
# Import required functions and data

from routes import CITIES, get_distance

from fare import (
    TRAIN_PREMIUMS,
    CLASS_DETAILS,
    calculate_passenger_fare,
    calculate_travel_time,
    calculate_subtotal,
    apply_promo_code,
    is_valid_promo_code
)


# Function to accept a valid positive number

def get_positive_number(message):

    while True:
        try:
            number = float(input(message))

            if number > 0:
                return number

            print("Please enter a number greater than zero.")

        except ValueError:
            print("Invalid input. Please enter a number.")


# Function to accept a valid positive integer

def get_positive_integer(message):

    while True:
        try:
            number = int(input(message))

            if number > 0:
                return number

            print("Please enter a number greater than zero.")

        except ValueError:
            print("Please enter a valid whole number.")


# Function to accept a valid menu selection

def get_menu_choice(options, message):

    while True:
        try:
            choice = int(input(message))

            if 1 <= choice <= len(options):
                return options[choice - 1]

            print("Invalid selection. Please choose from the menu.")

        except ValueError:
            print("Please enter a valid number.")


# Function to display available cities

def display_cities():

    print("\nAVAILABLE CITIES")

    for i in range(len(CITIES)):
        print(i + 1, ".", CITIES[i])


# Function to display available trains

def display_trains():

    trains = list(TRAIN_PREMIUMS.keys())

    print("\nAVAILABLE TRAINS")

    for i in range(len(trains)):
        print(i + 1, ".", trains[i])

    return trains


# Function to display available classes

def display_classes():

    classes = list(CLASS_DETAILS.keys())

    for i in range(len(classes)):
        print(i + 1, ".", classes[i])

    return classes


# Main booking function

def railway_booking():

    print("\n===================================")
    print("     WELCOME TO RAILWAY BOOKING")
    print("===================================")

    # Select source and destination

    display_cities()

    while True:

        source = get_menu_choice(
            CITIES,
            "\nSelect source city number: "
        )

        destination = get_menu_choice(
            CITIES,
            "Select destination city number: "
        )

        if source == destination:
            print("Source and destination cannot be the same.")
            continue

        distance = get_distance(source, destination)

        if distance is None:
            print("Sorry, this route is not available.")
            continue

        break

    print("\nSelected Route:", source, "to", destination)
    print("Distance:", distance, "km")

    # Select train

    trains = display_trains()

    train_type = get_menu_choice(
        trains,
        "\nSelect train number: "
    )

    # Select travel class

    classes = display_classes()

    travel_class = get_menu_choice(
        classes,
        "\nSelect travel class number: "
    )

    # Calculate journey time

    travel_time = calculate_travel_time(distance, train_type)

    hours = int(travel_time)
    minutes = round((travel_time - hours) * 60)

    if minutes == 60:
        hours += 1
        minutes = 0

    print("\nEstimated Travel Time:", hours, "hours", minutes, "minutes")

    # Get number of passengers

    passenger_count = get_positive_integer(
        "\nEnter number of passengers: "
    )

    passenger_details = []
    passenger_fares = []

    # Collect details of each passenger

    for i in range(passenger_count):

        print("\n-----------------------------")
        print("PASSENGER", i + 1)
        print("-----------------------------")

        age = get_positive_number("Enter passenger age: ")

        baggage_weight = get_positive_number(
            "Enter baggage weight in kg: "
        )

        # Calculate individual passenger fare

        fare_details = calculate_passenger_fare(
            distance,
            age,
            train_type,
            travel_class,
            baggage_weight
        )

        passenger_fares.append(fare_details["total_fare"])

        passenger_details.append({
            "age": age,
            "baggage": baggage_weight,
            "fare_details": fare_details
        })

    # Calculate subtotal

    subtotal = calculate_subtotal(passenger_fares)

    # Ask for promotional code

    print("\n===================================")
    print("           PROMO CODE")
    print("===================================")

    promo_code = input(
        "Enter promo code (press Enter to skip): "
    )

    if promo_code.strip() != "" and not is_valid_promo_code(promo_code):
        print("Invalid promo code. No discount applied.")

    discount, final_amount = apply_promo_code(
        subtotal,
        promo_code
    )

    # Display final booking summary

    print("\n===================================")
    print("        FINAL BOOKING SUMMARY")
    print("===================================")

    print("Source:", source)
    print("Destination:", destination)
    print("Distance:", distance, "km")
    print("Train:", train_type)
    print("Class:", travel_class)
    print("Travel Time:", hours, "hours", minutes, "minutes")

    print("\nINDIVIDUAL PASSENGER DETAILS")

    for i in range(len(passenger_details)):

        details = passenger_details[i]
        fare = details["fare_details"]

        print("\nPassenger", i + 1)
        print("Age:", details["age"])
        print("Baggage:", details["baggage"], "kg")
        print("Basic Fare: Rs.", round(fare["basic_fare"], 2))
        print("Senior Discounted Fare: Rs.", round(fare["discounted_fare"], 2))
        print("After Train Premium: Rs.", round(fare["train_fare"], 2))
        print("After Class Premium: Rs.", round(fare["class_fare"], 2))
        print("Baggage Fee: Rs.", round(fare["baggage_fee"], 2))
        print("Surcharge: Rs.", round(fare["surcharge"], 2))
        print("Total Passenger Fare: Rs.", round(fare["total_fare"], 2))

    print("\n===================================")
    print("Subtotal: Rs.", round(subtotal, 2))
    print("Promo Discount: Rs.", round(discount, 2))
    print("FINAL AMOUNT: Rs.", round(final_amount, 2))
    print("===================================")

    print("\nThank you for choosing our Railway Booking System!")
    print("Have a safe journey!")


# Start the application

if __name__ == "__main__":

    railway_booking()
