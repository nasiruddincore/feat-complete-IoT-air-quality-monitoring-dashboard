import time
import random
import csv

def generate_sensor_data():
    return {
        "temp": round(random.uniform(20.0, 35.0), 2),
        "humidity": round(random.uniform(30.0, 70.0), 2),
        "air_quality": random.randint(100, 500)
    }

def log_data(data):
    with open('data/sensor_logs.csv', 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([time.ctime(), data['temp'], data['humidity'], data['air_quality']])

print("Starting Virtual Air Quality Simulation...")
try:
    while True:
        data = generate_sensor_data()
        print(f"Data: {data}")
        if data['air_quality'] > 400:
            print("ALERT: Poor Air Quality Detected!")
        log_data(data)
        time.sleep(5)
except KeyboardInterrupt:
    print("Simulation Stopped.")