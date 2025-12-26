
import csv
import random
import datetime

def generate_sales_data(filename="data/sales_data.csv", num_records=100):
    regions = [
        {"name": "North America", "lat_range": (30, 60), "lon_range": (-130, -70)},
        {"name": "Europe", "lat_range": (35, 70), "lon_range": (-10, 40)},
        {"name": "Asia Pacific", "lat_range": (-10, 50), "lon_range": (100, 150)},
        {"name": "Latin America", "lat_range": (-50, 20), "lon_range": (-80, -35)}
    ]

    header = ["region_name", "latitude", "longitude", "sales_amount", "growth_percentage", "date"]
    
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(header)
        
        for _ in range(num_records):
            region = random.choice(regions)
            lat = random.uniform(*region["lat_range"])
            lon = random.uniform(*region["lon_range"])
            sales = round(random.uniform(1000, 100000), 2)
            growth = round(random.uniform(-10, 50), 2)
            
            # Random date in 2024
            start_date = datetime.date(2024, 1, 1)
            end_date = datetime.date(2024, 12, 31)
            time_between_dates = end_date - start_date
            days_between_dates = time_between_dates.days
            random_number_of_days = random.randrange(days_between_dates)
            random_date = start_date + datetime.timedelta(days=random_number_of_days)
            
            writer.writerow([region["name"], round(lat, 4), round(lon, 4), sales, growth, random_date])

if __name__ == "__main__":
    generate_sales_data()
