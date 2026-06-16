from datetime import datetime, timedelta

def calculate_eta(flights):
    print("\n----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
    search_id = input("Nhập mã chuyến bay cần tính: ").strip().upper()
    
    target_flight = None
    for flight in flights:
        if flight["flight_id"] == search_id:
            target_flight = flight
            break
            
    if not target_flight:
        print(f">> Không tìm thấy chuyến bay có mã {search_id}!")
        return

    depart_time_str = target_flight["depart_time"]
    duration = target_flight["duration_min"]
    
    depart_datetime = datetime.strptime(depart_time_str, "%Y-%m-%d %H:%M:%S")

    eta_datetime = depart_datetime + timedelta(minutes=duration)
    
    eta_str = eta_datetime.strftime("%Y-%m-%d %H:%M:%S")
    
    print(f"-> Chuyến bay {search_id} cất cánh lúc: {depart_time_str}")
    print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta_str}")