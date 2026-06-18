import oracledb
import folium

host_name = 'localhost'
oracle_port = 1521
service_name='xe'

conn= oracledb.connect(
    
    user='education',
    password='1234',
    host=host_name,
    port=oracle_port,
    service_name=service_name
)

cursor= conn.cursor()

market_map = folium.Map(location=[37.2634485,127.0286427],zoom_start=10)
market_map.save('../saveFiles/market_map.html')

sql = "select * from delivery_apps order by idx asc"

cursor.execute(sql)

for rs in cursor:
    idx=rs[0]
    sigun = rs[1]
    str = rs[2]
    addr = rs[3]
    latitude = rs[4]
    longitude = rs[5]
    
    folium.Marker([latitude,longitude],
                  popup=str).add_to(market_map)
    print(str,latitude,longitude)
    
market_map.save('../saveFiles/market_map_marker.html')
