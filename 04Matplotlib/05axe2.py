


import pandas as pd
import matplotlib.pyplot as plt

## 한글깨짐처리 start
from matplotlib import font_manager,rc
font_path = "../resData/malgun.ttf"
font_name = font_manager.FontProperties(fname=font_path).get_name()
rc('font', family = font_name)
## 한글깨짐처리 end

# 데이터프레임 만들기
df = pd.read_excel('../resData/시도별_전출입_인구수.xlsx', engine='openpyxl', header=0)
print(df.head())

# 데이터 전처리 시작
df = df.ffill()
#print(df.head())
mask = (df['전출지별']=='서울특별시') & (df['전입지별']!='서울특별시')
df_seoul = df[mask]

df_seoul = df_seoul.drop(['전출지별'], axis=1)
df_seoul.rename({'전입지별':'전입지'}, axis=1, inplace = True)
df_seoul.set_index('전입지', inplace=True)
print(df_seoul)

sr_one = df_seoul.loc['경기도']
# print(sr_one)

# 데이터 전처리 완료

plt.style.use('ggplot')
# 캔버스의 크기 지정
fig = plt.figure(figsize=(20,5))
# 2행 1열중 1번째 영역에 Axe 객체 생성
axe1 = fig.add_subplot(2, 1, 1)
# Axe 객체에 plot 함수로 그래프 생성
axe1.plot(sr_one, marker='*', markersize=10, markerfacecolor='green', color='olive', linewidth=2, label='서울->경기')

# 범례 표시
axe1.legend(loc='best')
# y축 범위
axe1.set_ylim(50000,800000)
# 타이틀 및 라벨 설정
axe1.set_title('서울 -> 경기 인구 이동', size=20)
axe1.set_xlabel('기간',size=12)
axe1.set_ylabel('이동인구수', size=12)
axe1.set_xticklabels(sr_one.index, rotation=75)
axe1.tick_params(axis='x', labelsize=20)
axe1.tick_params(axis='y', labelsize=10)


plt.show()