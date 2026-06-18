import oracledb
import folium

# 1. 사용자로부터 시군명 입력 받기
input_sigun = input("조회할 시군명을 입력하세요 (예: 수원시): ").strip()

host_name = 'localhost'
oracle_port = 1521
service_name = 'xe'

# 데이터베이스 연결
conn = oracledb.connect(
    user='education',
    password='1234',
    host=host_name,
    port=oracle_port,
    service_name=service_name
)

cursor = conn.cursor()

# 기본 지도 생성 (초기 중심점)
market_map = folium.Map(location=[37.2634485, 127.0286427], zoom_start=11)

# 2. SQL 쿼리 수정: WHERE 절을 추가하여 입력받은 시군 데이터만 조회
# 바인딩 변수(:sigun)를 사용하여 SQL 인젝션을 방지합니다.
sql = "SELECT * FROM delivery_apps WHERE sigun = :sigun ORDER BY idx ASC"

cursor.execute(sql, sigun=input_sigun)

# 데이터 존재 여부 확인을 위한 카운트 변수
count = 0

for rs in cursor:
    idx = rs[0]
    sigun = rs[1]
    store_name = rs[2]  # 내장 함수명인 str 대신 store_name 변수명 사용 권장
    addr = rs[3]
    latitude = rs[4]
    longitude = rs[5]
    
    # 마커 추가
    folium.Marker(
        [latitude, longitude],
        popup=store_name
    ).add_to(market_map)
    
    print(store_name, latitude, longitude)
    count += 1

# 자원 해제
cursor.close()
conn.close()

# 3. 데이터가 존재할 때만 입력받은 시군명으로 HTML 파일 저장
if count > 0:
    file_name = f'../saveFiles/delivery_map_{input_sigun}.html'
    market_map.save(file_name)
    print(f"--- 지도가 성공적으로 생성되었습니다: {file_name} ---")
else:
    print(f"--- 입력하신 '{input_sigun}'에 해당하는 데이터가 없습니다. ---")