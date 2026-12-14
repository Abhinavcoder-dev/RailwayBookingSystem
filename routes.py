
# List of all available cities

CITIES = [
    "New Delhi",
    "Mumbai",
    "Kolkata",
    "Chennai",
    "Hyderabad"
]


# Dictionary containing railway routes and distances

ROUTES = {
    "New Delhi": {
        "Mumbai": 1460,
        "Kolkata": 1525,
        "Chennai": 2200,
        "Hyderabad": 1670
    },

    "Mumbai": {
        "Kolkata": 1970,
        "Chennai": 1300,
        "Hyderabad": 711
    },

    "Kolkata": {
        "Chennai": 1200,
        "Hyderabad": 1600
    },

    "Chennai": {
        "Hyderabad": 633
    }
}


# Function to find the distance between two cities

def get_distance(source, destination):

    if source in ROUTES:
        if destination in ROUTES[source]:
            return ROUTES[source][destination]

    if destination in ROUTES:
        if source in ROUTES[destination]:
            return ROUTES[destination][source]

    return None
