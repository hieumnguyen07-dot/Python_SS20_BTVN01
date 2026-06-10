players_data = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]

def calculate_kda(kills, deaths, assists):
    return (kills + assists) / deaths

def process_player_stats(players_data):
    print("--- BẢNG XẾP HẠNG KDA ---")
    
    for player in players_data:
        name, kills_str, deaths_str, assists_str = player
        
        try:
            kills = int(kills_str)
            deaths = int(deaths_str)
            assists = int(assists_str)
            
            kda = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {name} có chỉ số KDA là: {kda}")
            
        except ZeroDivisionError:
            print(f"Tuyển thủ {name}: KDA Hoàn hảo (Perfect Game)!")
            
        except ValueError:
            print(f"Tuyển thủ {name}: Lỗi dữ liệu không hợp lệ!")
            
    print("--- HOÀN TẤT ---")

process_player_stats(players_data)