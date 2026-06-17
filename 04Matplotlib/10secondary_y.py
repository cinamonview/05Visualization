

#모듈 임포트
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib import font_manager, rc
#폰트 설정
font_path = "../resData/malgun.ttf"
font_name = font_manager.FontProperties(fname=font_path).get_name()
rc('font',family=font_name)

# 그래픽 스타일 설정
plt.style.use('ggplot')
'''
axes.unicode_minus :
    그래프에 음수기호를 유니코드가 아닌 ASCII코드로
    출력되도록 하는 설정.
    이 설정이 없으면 - 기호(음수기호)를 인식하지 못해
    깨짐현상이 발생된다.
'''
plt.rcParams['axes.unicode_minus'] = False


# 엑셀파일을 데이터프레임으로 변환. header옵션이 없으므로 
# 첫행은 타이틀로 인식
# 데이터 프레임을 엑셀에서 긁어 와서 만든다

df = pd.read_excel('../resData/남북한_발전_전력량.xlsx',engine='openpyxl')
# 엑셀의 인덱스 5~8까지, 즉 북한의 합계~원자력 행을 선택해서 변수에 저장
df = df.loc[5:9]
# 전력량 컬럼을 삭제한 후 원본 데이터 프레임에 적용
df.drop('전력량 (억㎾h)', axis='columns',inplace=True)
# 첫번째 컬럼을 인덱스로 지정한 후 원본 데이터 프레임에 적용한다.
df.set_index('발전 전력별',inplace=True)
# 데이터프레임을 클래스 속성 T를 사용해서 전치(행과 열을 서로 교환해준다)
df = df.T

# 증감률(변동율) 계산을 위해 '합계'를 '총발전량'으로 이름 변경
df = df.rename(columns={'합계':'총발전량'})
# 총발전량 컬럼의 데이터를 1행씩 뒤로 이동(shift)시킨 후 새로운 컬럼으로 복사한다.
df['총발전량 - 1년'] = df['총발전량'].shift(1)
# 증감률을 계산하여 새로운 컬럼을 생성한다. 
df['증감률'] = ((df['총발전량']/df['총발전량 - 1년'])-1)*100


'''
수력, 화력 데이터를 이용해서 2개의 축을 가진 그래프를 생성한다.
수직형 막대 그래프가 겹쳐지지 (stacked) 않도록 설정한다.
'''
axe1 = df[['수력','화력']].plot(kind ='bar', figsize=(20,10), width=0.7, stacked=True)
# twinx 함수로 Axe객체의 복사본을 생성한다.
axe2 = axe1.twinx()
'''
생성된 복사본은 꺾은선그래프 (kind 옵션이 없을때 default값)를 생성한다.
증감률 컬럼을 사용하고, ls옵션은 선 스타일을 점선으로 설정한다.
'''
axe2.plot(df.index,df.증감률, ls='--', marker='o', markersize=20, color='red',label='전년대비 증감률(%)')
# y축의 범위 설정
axe1.set_ylim(0,500)
axe2.set_ylim(-50,50)

# 라벨 설정
axe1.set_xlabel('연도',size=20)
axe1.set_ylabel('발전량 (억㎾h)')
axe2.set_ylabel('전년 대비 증감률(%)')
# 타이틀, 범례 표시
plt.title('북한 전력 발전량 (1990~2016)',size=30)
axe1.legend(loc='upper left')

plt.show()