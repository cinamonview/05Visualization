import requests,json


url ='https://openapi.gg.go.kr/GGEXPSDLV'

params = dict(
    type='json',
    pSize='20',
    KEY='ed088f48258e4706bc13c4ab05c2bf68'
)

raw_data = requests.get(url= url, params=params)
binary_data = raw_data.content
json_data = json.loads(binary_data)
print(json_data)

for jd in json_data['GGEXPSDLV'][1]['row']:
    SIGUN_NM = jd['SIGUN_NM'] #시,군의 이름
    STR_NM = jd['STR_NM']  #매장의 이름
    REFINE_LOTNO_ADDR = jd['REFINE_LOTNO_ADDR'] # 주소
    REFINE_WGS84_LAT = jd['REFINE_WGS84_LAT'] #위도
    REFINE_WGS84_LOGT = jd['REFINE_WGS84_LOGT'] #경도
    print(SIGUN_NM,STR_NM, REFINE_WGS84_LAT, REFINE_WGS84_LOGT)