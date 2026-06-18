import oracledb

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

SIGUN_NM = "나의 시군"
STR_NM = "코스모식땅"
REFINE_LOTNO_ADDR="서울시 금천구 가산동 월드메르디앙"
REFINE_WGS84_LAT = 37.1234
REFINE_WGS84_LOGT=126.1234


sql="""insert into delivery_apps (idx, sigun,str,addr,latitude, longitude)
    values(delivery_apps_num.nextval, :sigun, :str, :addr, :latitude, :longitude)"""
    
    
try:
    #쿼리문 실행시 인파라미터에 값 설정
    cursor.execute(sql, sigun = SIGUN_NM,
                   str=STR_NM,
                   addr= REFINE_LOTNO_ADDR,
                   latitude=REFINE_WGS84_LAT,
                   longitude=REFINE_WGS84_LOGT)
    
    # 쿼리 실행에 문제가 없다면 커밋해서 실제 테이블에 적용
    conn.commit()
    print("1개의 레코드 입력")
    
except Exception as e:
    # 예외가 발생된다면 롤빽
    conn.rollback()
    print("insert 실행시 오류발생",e)
#모든 작업이 완료되면 DB연결 해제하여 자원을 해제하도록 한드아    
conn.close()