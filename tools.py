from langchain_core.tools import tool

FLIGHTS_DB = {
    ("Hà Nội", "Đà Nẵng"): [
        {"airline": "Vietnam Airlines", "departure": "06:00", "arrival": "07:20", "price": 1_450_000, "class": "economy"},
        {"airline": "Vietnam Airlines", "departure": "14:00", "arrival": "15:20", "price": 2_800_000, "class": "business"},
        {"airline": "VietJet Air", "departure": "08:30", "arrival": "09:50", "price": 890_000, "class": "economy"},
        {"airline": "Bamboo Airways", "departure": "11:00", "arrival": "12:20", "price": 1_200_000, "class": "economy"},
    ],

    ("Hà Nội", "Phú Quốc"): [
        {"airline": "Vietnam Airlines", "departure": "07:00", "arrival": "09:15", "price": 2_100_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "10:00", "arrival": "12:15", "price": 1_350_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "16:00", "arrival": "18:15", "price": 1_100_000, "class": "economy"},
    ],

    ("Hà Nội", "Hồ Chí Minh"): [
        {"airline": "Vietnam Airlines", "departure": "06:00", "arrival": "08:10", "price": 1_600_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "07:30", "arrival": "09:40", "price": 950_000, "class": "economy"},
        {"airline": "Bamboo Airways", "departure": "12:00", "arrival": "14:10", "price": 1_300_000, "class": "economy"},
        {"airline": "Vietnam Airlines", "departure": "18:00", "arrival": "20:10", "price": 3_200_000, "class": "business"},
    ],

    ("Hồ Chí Minh", "Đà Nẵng"): [
        {"airline": "Vietnam Airlines", "departure": "09:00", "arrival": "10:20", "price": 1_300_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "13:00", "arrival": "14:20", "price": 780_000, "class": "economy"},
    ],

    ("Hồ Chí Minh", "Phú Quốc"): [
        {"airline": "Vietnam Airlines", "departure": "08:00", "arrival": "09:00", "price": 1_100_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "15:00", "arrival": "16:00", "price": 650_000, "class": "economy"},
    ],
}


HOTELS_DB = {
    "Đà Nẵng": [
        {"name": "Mường Thanh Luxury", "stars": 5, "price_per_night": 1_800_000, "area": "Mỹ Khê", "rating": 4.5},
        {"name": "Sala Danang Beach", "stars": 4, "price_per_night": 1_200_000, "area": "Mỹ Khê", "rating": 4.3},
        {"name": "Fivitel Danang", "stars": 3, "price_per_night": 650_000, "area": "Sơn Trà", "rating": 4.1},
        {"name": "Memory Hostel", "stars": 2, "price_per_night": 250_000, "area": "Hải Châu", "rating": 4.6},
        {"name": "Christina's Homestay", "stars": 2, "price_per_night": 350_000, "area": "An Thượng", "rating": 4.7},
    ],

    "Phú Quốc": [
        {"name": "Vinpearl Resort", "stars": 5, "price_per_night": 3_500_000, "area": "Bãi Dài", "rating": 4.4},
        {"name": "Sol by Meliá", "stars": 4, "price_per_night": 1_500_000, "area": "Bãi Trường", "rating": 4.2},
        {"name": "Lahana Resort", "stars": 3, "price_per_night": 800_000, "area": "Dương Đông", "rating": 4.0},
        {"name": "9Station Hostel", "stars": 2, "price_per_night": 200_000, "area": "Dương Đông", "rating": 4.5},
    ],

    "Hồ Chí Minh": [
        {"name": "Rex Hotel", "stars": 5, "price_per_night": 2_800_000, "area": "Quận 1", "rating": 4.3},
        {"name": "Liberty Central", "stars": 4, "price_per_night": 1_400_000, "area": "Quận 1", "rating": 4.1},
        {"name": "Cochin Zen Hotel", "stars": 3, "price_per_night": 550_000, "area": "Quận 3", "rating": 4.4},
        {"name": "The Common Room", "stars": 2, "price_per_night": 180_000, "area": "Quận 1", "rating": 4.6},
    ],
}

@tool(description="Tìm chuyến bay")
def search_flights(origin: str, destination: str) -> str:

    def format_price(price: int) -> str:
        return f"{price:,}".replace("_", ".")
    
    #Tìm theo chiều thuận
    key = (origin, destination)
    flights = FLIGHTS_DB.get(key, [])

    #Nếu không có thì thử chiều ngược lại
    reversed_flag = False
    if not flights:
        key = (destination, origin)
        flights = FLIGHTS_DB.get(key, [])
        reversed_flag = True
    
    # Nêu vẫn không có
    if not flights:
        return f"Không tìm thấy chuyến bay từ {origin} đến {destination}."
    
    # Format kết quả
    result = []
    header = f"Các chuyến bay từ {origin} đến {destination}: "
    if reversed_flag:
        header += " (hiển thị chiều ngược)"
    
    result.append(header)

    for flight in flights:
        line = (f"{flight['airline']} - Khởi hành: {flight['departure']}, Đến: {flight['arrival']}, Giá: {format_price(flight['price'])} VND, Hạng: {flight['class']}")
        result.append(line)

    return "\n".join(result)

    pass

@tool(description="Tìm khách sạn")
def search_hotels(city: str, max_price_per_night: int = 99999999) -> str:
    
    def format_price(Price: int) -> str:
        return f"{Price:,}".replace("_", ".")

    #Lấy danh sách khách sạn thoe thành phố
    hotels =  HOTELS_DB.get(city)

    if not hotels:
        return f"Không tìm thấy dữ liệu khách sạn tại {city}."

    #Lọc theo giá
    filtered = [h for h in hotels if h["price_per_night"] <= max_price_per_night]

    #Nếu không có kết quả
    if not filtered:
        return (f"Không tìm thấy khách sạn tại {city} với giá dưới "
                f"{format_price(max_price_per_night)} VND/đêm. Hãy thử tăng ngân sách.")

    # Sắp xếp theo rating giảm dần
    filtered.sort(key = lambda x: x["rating"], reverse = True)

    # Format kết quả
    result = [f"Khách sạn tại {city} (<= {format_price(max_price_per_night)} VND/đếm):"]

    for h in filtered:
        line = (f"{h['name']} - {h['stars']} sao, Giá: {format_price(h['price_per_night'])} VND/đêm, Khu vực: {h['area']}, Đánh giá: {h['rating']}")
        result.append(line)

    return "\n".join(result)

    pass

@tool(description="Tính toán ngân sách")
def calculate_budget(
    flight_price: int,
    hotel_price_per_night: int,
    nights: int,
    total_budget: int
) -> str:

    try:
        def format_price(price: int) -> str:
            return f"{price:,}".replace("_", ".") + "đ"

        hotel_total = hotel_price_per_night * nights
        total_cost = flight_price + hotel_total
        remaining = total_budget - total_cost

        result = []
        result.append("Bảng chi phí:")
        result.append(f"- Vé máy bay: {format_price(flight_price)}")
        result.append(f"- Khách sạn: {format_price(hotel_total)}")
        result.append("---")
        result.append(f"Tổng chi: {format_price(total_cost)}")
        result.append(f"Ngân sách: {format_price(total_budget)}")

        if remaining >= 0:
            result.append(f"Còn lại: {format_price(remaining)}")
        else:
            result.append(f"Vượt ngân sách {format_price(abs(remaining))}! Cần điều chỉnh.")

        return "\n".join(result)

    except Exception:
        return "Lỗi: dữ liệu đầu vào không hợp lệ."
    
    pass