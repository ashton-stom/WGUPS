from datetime import datetime, timedelta
from data_loader import distance_between
from trip_plan import TRIPS


def simulate_routes(packages, address_indices, distance_rows):
    truck_available = {1: timedelta(hours=8), 2: timedelta(hours=8)}
    truck_miles = {1: 0.0, 2: 0.0}
    deliveries = {}

    for truck, earliest_departure, package_ids in TRIPS:
        hour, minute = map(int, earliest_departure.split(":"))
        scheduled = timedelta(hours=hour, minutes=minute)

        departure = max(scheduled, truck_available[truck])
        clock = departure
        current_address = "HUB"
        stops = {}

        for package_id in package_ids:
            address = packages.lookup(package_id)[0]
            if package_id == 9:
                address = "410 S State St"
            stops.setdefault(address, []).append(package_id)

        priority_stop = packages.lookup(15)[0] if 15 in package_ids else None

        while stops:
            if priority_stop is not None:
                next_address = priority_stop
                priority_stop = None
            else:
                next_address = min(
                    stops,
                    key=lambda address: (
                        distance_between(
                            current_address, address, address_indices, distance_rows
                        ),
                        address_indices[address],
                    ),
                )

            leg_miles = distance_between(
                current_address, next_address, address_indices, distance_rows
            )
            truck_miles[truck] += leg_miles
            clock += timedelta(hours=leg_miles / 18)
            current_address = next_address

            for package_id in stops.pop(next_address):
                deliveries[package_id] = (truck, departure, clock)

        return_miles = distance_between(
            current_address, "HUB", address_indices, distance_rows
        )
        truck_miles[truck] += return_miles
        truck_available[truck] = clock + timedelta(hours=return_miles / 18)

    return deliveries, truck_miles


def deadline_time(text):
    text = text.strip().upper()
    if text == "EOD":
        return timedelta(hours=17)

    if text.endswith(("AM", "PM")):
        time_format = "%I:%M:%S %p" if text.count(":") == 2 else "%I:%M %p"
    else:
        time_format = "%H:%M:%S" if text.count(":") == 2 else "%H:%M"

    parsed = datetime.strptime(text, time_format)
    return timedelta(hours=parsed.hour, minutes=parsed.minute, seconds=parsed.second)