import pandas as pd
import matplotlib.pyplot as plt
import squarify
import random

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

import pandas as pd
import matplotlib.pyplot as plt
import squarify
import random  # <-- [핵심 추가] 색상을 무작위로 섞기 위해 가져옵니다!

# (1~4번 데이터 전처리 및 필터링 과정은 동일)
dong_counts = df['dong'].value_counts()
dong_counts = dong_counts[dong_counts >= 3]

# 5. 트리맵 시각화 설정
plt.figure(figsize=(16, 10))

# [핵심 변경] 넉넉하게 20가지 색상 세트를 가져온 뒤, 개수만큼 복사해서 늘려줍니다.
base_colors = plt.get_cmap('tab20').colors  # 20가지 기본 색상 리스트 추출
# 동네 개수가 20개가 넘을 수 있으므로 넉넉하게 3배로 늘려줍니다.
all_colors = list(base_colors) * 3 
# 데이터 개수만큼 딱 잘라냅니다.
colors = all_colors[:len(dong_counts)]

# [치트키] 색상 리스트의 순서를 무작위로 완전히 섞어버립니다! 
# 이렇게 하면 비슷한 크기의 사각형에 같은 색이 몰리는 현상이 완벽히 해결됩니다.
random.seed(42) # 실행할 때마다 색상 배치가 바뀌지 않고 고정되도록 기준점 설정
random.shuffle(colors)

# 라벨 생성
labels = [f"{dong}\n({count}개)" for dong, count in zip(dong_counts.index, dong_counts.values)]

# 트리맵 그리기
squarify.plot(sizes=dong_counts.values, 
              label=labels, 
              color=colors, # 섞인 색상 리스트 적용
              alpha=0.8, 
              pad=0, 
              text_kwargs={'fontsize': 12, 'weight': 'bold', 'color': 'black'})

# 타이틀 및 축 숨기기
plt.title("서울시 종로구 주요 동별 치킨집 분포 현황 (알록달록 테마)", fontsize=24, fontweight='bold', pad=25)
plt.axis('off')

# 6. 저장 및 출력
output_path = '../saveFiles/jongno_chicken_colorful_treemap.png'
plt.savefig(output_path, bbox_inches='tight')
print(f"색상 랜덤 셔플 완료! 저장 위치: {output_path}")

plt.show()