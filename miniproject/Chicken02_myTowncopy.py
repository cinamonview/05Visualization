import pandas as pd
import matplotlib.pyplot as plt
import squarify

# 한글 폰트 설정
plt.rc('font', family='Malgun Gothic')
plt.rcParams['axes.unicode_minus'] = False

# 1. 종로구 치킨집 CSV 데이터 불러오기
try:
    df = pd.read_csv('../resData/치킨집가공.csv', encoding='utf-8')
except UnicodeDecodeError:
    df = pd.read_csv('../resData/치킨집가공.csv', encoding='cp949')
# CSV 파일 읽어온 직후에 이 한 줄을 넣어보세요
print("현재 CSV의 컬럼 목록:", df.columns.tolist())


# 주소 예시: "서울 종로구 명륜3가 1-2" 또는 "서울특별시 종로구 혜화동 ..."
# 주소를 공백으로 자른 뒤, 3번째 단어(인덱스 2)가 보통 '동' 이름입니다.
# 예: ['서울', '종로구', '혜화동'] -> 혜화동 추출
df['dong'] = df['addr'].apply(lambda x: str(x).split()[2] if len(str(x).split()) > 2 else '기타')

# 이제 동별로 개수를 세어줍니다.
dong_counts = df['dong'].value_counts()

# 3. 트리맵 시각화
plt.figure(figsize=(14, 9))

# 동네가 많을 수 있으므로 시각적으로 겹치지 않게 다양한 색상(기본 20색) 지정
colors = plt.get_cmap('tab20')(range(len(dong_counts)))

# 사각형 안에 [동 이름\n(숫자개)] 형태로 글자가 나오도록 라벨 만들기
labels = [f"{dong}\n({count}개)" for dong, count in zip(dong_counts.index, dong_counts.values)]

squarify.plot(sizes=dong_counts.values, 
              label=labels, 
              color=colors, 
              alpha=0.8, 
              pad=True,
              text_kwargs={'fontsize': 11, 'weight': 'bold'}) # 글자 크기 및 굵기 조절

plt.title("서울시 종로구 동별 치킨집 분포 현황 (Treemap)", fontsize=20, fontweight='bold', pad=20)
plt.axis('off')

# 4. 결과물 이미지 저장
output_path = '../saveFiles/jongno_chicken_dong_treemap.png'
plt.savefig(output_path, bbox_inches='tight')
print(f"종로구 동별 트리맵 저장 완료: {output_path}")

plt.show()