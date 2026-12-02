# Student ID: 010903233

from datetime import datetime, timedelta
from pathlib import Path
from data_loader import load_distances, load_packages
from routing import simulate_routes


def read_query_time():
    text = input("Enter a time in 24-hour format (HH:MM): ").strip()
    parsed = datetime.strptime(text, "%H:%M")
    return timedelta(hours=parsed.hour, minutes=parsed.minute)


def print_package(package_id, query_time, packages, deliveries):
    address, deadline, city, zip_code, weight, initial_status, _ = (
        packages.lookup(package_id)
    )
    truck, departure, delivered_at = deliveries[package_id]

    if query_time >= delivered_at:
        delivery_time = str(delivered_at).split(".")[0]
        status = f"Delivered at {delivery_time}"
    elif query_time >= departure:
        status = "En Route"
    elif initial_status == "Delayed" and query_time < timedelta(hours=9, minutes=5):
        status = "Delayed"
    else:
        status = "At Hub"

    if package_id == 9 and query_time >= timedelta(hours=10, minutes=20):
        address, zip_code = "410 S State St", "84111"

    print(
        f"#{package_id:02} | Truck {truck} | {status} | "
        f"Due {deadline} | {address}, {city} {zip_code} | {weight} kg"
    )


def main():
    data_dir = Path(__file__).resolve().parent / "data"
    packages, _ = load_packages(data_dir / "packages.csv")
    indices, rows = load_distances(data_dir / "distances.csv")
    deliveries, miles = simulate_routes(packages, indices, rows)

    print("WGUPS Routing Program")
    print(f"Simulation complete. Packages delivered: {len(deliveries)}")
    print(f"Total mileage for all trucks: {sum(miles.values()):.1f} miles")

    while True:
        print("\n1. Look up one package")
        print("2. View all packages by truck")
        print("3. View final mileage")
        print("4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            try:
                package_id = int(input("Package ID: "))
            except ValueError:
                print("Enter a numeric package ID.")
                continue
            if package_id not in deliveries:
                print("Package ID not found.")
                continue

        if choice in ("1", "2"):
            try:
                query_time = read_query_time()
            except ValueError:
                print("Enter a valid time, such as 09:00 or 12:30.")
                continue

            print(f"\nPackage status at {query_time}")
            if choice == "1":
                print_package(package_id, query_time, packages, deliveries)
            else:
                for truck in sorted(miles):
                    print(f"\nTruck {truck} — assigned packages")
                    for package_id in sorted(deliveries):
                        if deliveries[package_id][0] == truck:
                            print_package(package_id, query_time, packages, deliveries)

        elif choice == "3":
            for truck, truck_miles in sorted(miles.items()):
                print(f"Truck {truck}: {truck_miles:.1f} miles")
            print(f"Total mileage for all trucks: {sum(miles.values()):.1f} miles")
        elif choice == "4":
            break
        else:
            print("Choose an option from 1 to 4.")


if __name__ == "__main__":
    main()