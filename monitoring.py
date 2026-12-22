def monitor_engine(temp_readings):
    alert_count = 0
    normal_count = 0
    threshold = 85.0  # warning limit

    print("--- Engine Temperature Report ---")
    for temp in temp_readings:
        if temp > threshold:
            print(f"ALERT: High Temp ({temp}°C) detected!")
            alert_count += 1
        else:
            normal_count += 1

    return alert_count, normal_count

#sample data
log_data = [65.4, 78.2, 92.1, 88.5, 71.0, 95.4]
