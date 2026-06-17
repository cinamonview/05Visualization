import pandas as pd
import matplotlib.pyplot as plt

## 한글깨짐처리 start
from matplotlib import font_manager, rc
font_path = "../resData/malgun.ttf"
font_name = font_manager.FontProperties(fname=font_path).get_name()
rc('font', family = font_name)
## 한글깨짐처리 end

# 1. 데이터프레임 만들기
df = pd.read_excel('../resData/시도별_전출입_인구수.xlsx', engine='openpyxl', header=0)

# 2. 데이터 전처리 시작
df = df.ffill()

# 강원도 -> 서울특별시 추출
mask = (df['전출지별'] == '강원도') & (df['전입지별'] == '서울특별시')
df_gangwon = df[mask]

df_gangwon = df_gangwon.drop(['전출지별'], axis=1)
df_gangwon.rename({'전입지별': '전입지'}, axis=1, inplace=True)
df_gangwon.set_index('전입지', inplace=True)

# 현재 전입지는 '서울특별시' 하나이므로 바로 추출
sr_one = df_gangwon.loc['서울특별시']

# ----------------------------------------------------
# [iloc 해결 핵심] 
# 데이터의 인덱스 목록에서 1980(또는 '1980')과 2017(또는 '2017')의 실제 위치 번호를 찾습니다.
# 어떤 형식으로 들어있든 에러 없이 위치를 스스로 찾아내도록 만듭니다.

# 인덱스를 다 편하게 다루기 위해 리스트로 변환 (공백 제거 및 문자로 통일해서 비교)
idx_list = sr_one.index.map(str).str.strip().str.split('.').str[0].tolist()

# 1980년과 2017년의 인덱스 번호(위치) 찾기
start_idx = idx_list.index('1980')
end_idx = idx_list.index('2017') + 1 # iloc 슬라이싱은 끝 번호가 포함 안 되므로 +1

# 위에서 구한 인덱스 번호로 안전하게 iloc 슬라이싱 적용!
sr_one = sr_one.iloc[start_idx:end_idx]
# ----------------------------------------------------

# [디버깅용] 데이터가 잘 잘렸는지 눈으로 확인해보기
print("--- [확인] iloc로 잘라낸 연도 범위 ---")
print(sr_one.index.tolist())
print("-------------------------------------")


# 3. 그래프 그리기
plt.style.use('ggplot')

fig = plt.figure(figsize=(15, 6))
axe1 = fig.add_subplot(1, 1, 1)

# 그래프 그리기
axe1.plot(sr_one, marker='o', markersize=6, markerfacecolor='green', color='olive', linewidth=2, label='강원->서울')
axe1.legend(loc='best', fontsize=12)

# y축 범위 및 눈금 (0 ~ 10만까지 2만 단위 고정)
axe1.set_ylim(0, 100000)
axe1.set_yticks([0, 20000, 40000, 60000, 80000, 100000])

# 타이틀 및 라벨 설정
axe1.set_title('강원 -> 서울 인구 이동 (1980 ~ 2017)', size=18)
axe1.set_xlabel('기간', size=12)
axe1.set_ylabel('이동인구수', size=12)

# x축 라벨 배치 수정
axe1.set_xticks(range(len(sr_one.index)))
axe1.set_xticklabels(sr_one.index, rotation=75)
axe1.tick_params(axis='x', labelsize=10)
axe1.tick_params(axis='y', labelsize=10)

plt.tight_layout()
plt.show()