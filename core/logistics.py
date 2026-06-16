import math

def display_logistics(flights):
    print("\n----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    if not flights:
        print("Hiện chưa có chuyến bay nào trong hệ thống.")
        return
        
    for idx, flight in enumerate(flights, start=1):
        
        water_boxes = math.ceil(flight["passengers"] / 10)
        print(f"{idx}. Mã: {flight['flight_id']} | "
              f"Khởi hành: {flight['depart_time']} | "
              f"Số khách: {flight['passengers']:<3} | "
              f"Dự phòng: {water_boxes} thùng nước.")