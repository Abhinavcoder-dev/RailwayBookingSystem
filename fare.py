
# Train premium values
TRAIN_PREMIUMS = {
    "Fast Passenger": 1.0,
    "Express": 1.25,
    "Superfast": 1.50
}


# Travel class details
CLASS_DETAILS = {
    "Sleeper": {
        "multiplier": 1.0,
        "free_baggage": 20
    },

    "AC 3-Tier": {
        "multiplier": 1.5,
        "free_baggage": 30
    },

    "AC 2-Tier": {
        "multiplier": 2.0,
        "free_baggage": 40
    }
}


# Step 1: Calculate basic distance fare

def calculate_slab_fare(distance):

    if distance <= 0:
        raise ValueError("Distance must be positive")

    fare = 100

    if distance <= 100:
        fare = fare + (distance * 1.0)

    elif distance <= 300:
        fare = fare + (100 * 1.0)
        fare = fare + ((distance - 100) * 0.80)

    else:
        fare = fare + (100 * 1.0)
        fare = fare + (200 * 0.80)
        fare = fare + ((distance - 300) * 0.60)

    return fare


# Step 2: Apply senior citizen discount

def apply_senior_discount(fare, age):

    if age > 60:
        fare = fare * 0.60

    return fare


# Step 3: Apply train premium

def apply_train_premium(fare, train_type):

    if train_type not in TRAIN_PREMIUMS:
        raise ValueError("Invalid train type")

    multiplier = TRAIN_PREMIUMS[train_type]

    return fare * multiplier


# Step 4: Apply travel class premium

def apply_class_premium(fare, travel_class):

    if travel_class not in CLASS_DETAILS:
        raise ValueError("Invalid travel class")

    multiplier = CLASS_DETAILS[travel_class]["multiplier"]

    return fare * multiplier


# Step 5: Calculate excess baggage fee

def calculate_baggage_fee(baggage_weight, travel_class):

    if baggage_weight <= 0:
        raise ValueError("Baggage weight must be positive")

    if travel_class not in CLASS_DETAILS:
        raise ValueError("Invalid travel class")

    allowance = CLASS_DETAILS[travel_class]["free_baggage"]

    if baggage_weight > allowance:
        extra_weight = baggage_weight - allowance
        return extra_weight * 15

    return 0


# Step 6: Calculate flat train surcharge

def calculate_surcharge(train_type):

    if train_type == "Superfast":
        return 100

    elif train_type == "Express":
        return 50

    elif train_type == "Fast Passenger":
        return 0

    else:
        raise ValueError("Invalid train type")


# Calculate the complete fare for one passenger

def calculate_passenger_fare(distance, age, train_type,
                             travel_class, baggage_weight):

    basic_fare = calculate_slab_fare(distance)

    discounted_fare = apply_senior_discount(basic_fare, age)

    train_fare = apply_train_premium(discounted_fare, train_type)

    class_fare = apply_class_premium(train_fare, travel_class)

    baggage_fee = calculate_baggage_fee(baggage_weight, travel_class)

    surcharge = calculate_surcharge(train_type)

    total_fare = class_fare + baggage_fee + surcharge

    return {
        "basic_fare": basic_fare,
        "discounted_fare": discounted_fare,
        "train_fare": train_fare,
        "class_fare": class_fare,
        "baggage_fee": baggage_fee,
        "surcharge": surcharge,
        "total_fare": total_fare
    }

# Average speed of different trains

TRAIN_SPEEDS = {
    "Superfast": 120,
    "Express": 110,
    "Fast Passenger": 90
}


# Calculate travel time

def calculate_travel_time(distance, train_type):

    if train_type not in TRAIN_SPEEDS:
        raise ValueError("Invalid train type")

    speed = TRAIN_SPEEDS[train_type]

    return distance / speed


# Calculate total fare of all passengers

def calculate_subtotal(passenger_fares):

    return sum(passenger_fares)


# Apply promotional discount

def apply_promo_code(subtotal, promo_code):

    promo_code = promo_code.upper().strip()

    if promo_code == "ADG20":
        discount = subtotal * 0.20

    elif promo_code == "WINTER500":
        discount = min(500, subtotal)

    else:
        discount = 0

    final_amount = subtotal - discount

    return discount, final_amount

def is_valid_promo_code(promo_code):

    promo_code = promo_code.upper().strip()

    return promo_code in ["ADG20", "WINTER500"]
