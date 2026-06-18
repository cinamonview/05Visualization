import pandas as pd
import matplotlib.pyplot as plt
import squarify

# 1. 한글 폰트 깨짐 방지 설정
plt.rc('font', family='Malgun Gothic') # Mac 사용자라면 'AppleGothic'
plt.rcParams['axes.unicode_minus'] = False

# 2. 치킨집 가공 CSV 데이터 불러오기
try:
    df = pd.read_csv('../resData/치킨집가공.csv', encoding='utf-8')
except UnicodeDecodeError:
    # 한글 깨짐이나 인코딩 에러 방지용 백업
    df = pd.read_csv('../resData/치킨집가공.csv', encoding='cp949')

# 3. [핵심] '소재지전체주소'에서 '동' 이름만 쏙 뽑아내기
# 주소를 공백으로 자른 뒤 3번째 단어(예: 당주동, 명륜2가)를 가져옵니다.
df['dong'] = df['소재지전체주소'].apply(lambda x: str(x).split()[2] if len(str(x).split()) > 2 else '기타')

# 4. 동별로 치킨집이 몇 개씩 있는지 개수 세기 (상위 15개 동네만 추출)
dong_counts = df['dong'].value_counts().head(15)

# 5. 트리맵 시각화 설정
plt.figure(figsize=(14, 9))

# Matplotlib의 안전한 컬러맵 호출 방식 사용
colors = plt.get_cmap('tab20')(range(len(dong_counts)))

# 사각형 안에 들어갈 라벨 만들기 (예: 혜화동\n(25개))
labels = [f"{dong}\n({count}개)" for dong, count in zip(dong_counts.index, dong_counts.values)]

# 트리맵 그리기
squarify.plot(sizes=dong_counts.values, 
              label=labels, 
              color=colors, 
              alpha=0.8, 
              pad=True,
              text_kwargs={'fontsize': 12, 'weight': 'bold'})

# 타이틀 및 축 숨기기
plt.title("서울시 종로구 동별 치킨집 분포 현황 (Top 15)", fontsize=22, fontweight='bold', pad=20)
plt.axis('off')

# 6. 결과물 이미지 저장 및 출력
output_path = '../saveFiles/jongno_chicken_dong_treemap.png'
plt.savefig(output_path, bbox_inches='tight')

print(f"\n--- [성공] 트리맵 시각화가 완료되었습니다! ---")
print(f"저장된 이미지 파일: {output_path}")

plt.show()