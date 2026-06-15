import pandas as pd

'''
◈ 행  인덱스 재배열 및 초기화 
reindex() 함수로 데이터프레임의 행 인덱스를 새로운 배열로 재 지정할 수 있음
기존 객체를 변경하지 않고 새로운 데이터프레임 객체를 반환

형식
DataFrame객체.reindex( 새로운 인덱스 배열 ）


reset_index() 함수를 활용하여 행 인덱스를 정수형 위치 인덱스로 초기화
이때 기존 행 인덱스는 열로 이동함
다른 경우와 마찬가지로 새로운 데이터프레임 객체 반환

형식
DataFrame객체.reset_index( ）

'''

# 딕셔너리를 3행 5열인 데이터 프레임으로 변환
dict_data = {'c0':[1,2,3],'c1':[4,5,6], 'c2':[7,8,9], 'c3':[10,11,12],'c4':[13,14,15]}

# 변환시 인덱스 추가
df = pd.DataFrame(dict_data, index=['r0','r1','r2'])

print(f"{'최초출력':-^50}")
# 인덱스를 지정했으므로 숫자형이 아닌 문자형으로 출력됨
print(df)

# 새로운 인덱스로 사용할 리스트 선언
new_index1 = ['r0','r1','r2','r3','r4']
# 인덱스를 재지정하는 경우 새롭게 생성된 인덱스는 NaN으로 채워진다
# NaN이란 NaN은 Not a Number의 약자로, 컴퓨터 과학(특히 데이터 분석과 프로그래밍)에서 "숫자가 아님"을 나타내는 특수한 표기입니다.
new_df2 = df.reindex(new_index1)
print(f"{' 인덱스 재지정 후 출력':-^50}")
print(new_df2)

# 완전히 새로운 인덱스로 재지정하면 모든데이터가 NaN으로 초기화된다.
new_index2 = ['kor','eng','math','music','physical']
subject_df = df.reindex(new_index2)
print(f"{'과목 인덱스 재지정 후 출력':-^50}")
print(subject_df)

# fill_value를 사용하면 의미있는 데이터로 초기화 할 수 있다.
new_df3 = df.reindex(new_index1,fill_value=0)
print(f"{'fill_value 사용 후 출력':-^50}")
print(new_df3)

# 행 인덱스를 정수형 인덱스로 초기화한다. 이때 기존의 행 인덱스는 컬럼으로 이동한다.
new_df4 = df.reset_index()
print(f"{'인덱스 초기화 후 출력':-^50}")
print(new_df4)

# c0 컬럼을 인덱스로 지정한다. 
# 이때 c0는 데이터에서 삭제되고, 인덱스로 이동하여 적용된다.
new_df5 = df.set_index('c0')
print(f"{'c0를 인덱스로 지정':-^50}")
print(new_df5)

# 삭제된 c0 컬럼이 복원되면서 숫자형 인덱스로 변경된다.
new_df6 = new_df5.reset_index()
print(f"{'인덱스 초기화 후 출력':-^50}")
print(new_df6)

# 행 인덱스를 기준으로 내림차순 정렬
sort_df1 = new_df3.sort_index(ascending=False)
print(f"{'인덱스를 내림차순 정렬':-^50}")
print(sort_df1)

# 특정 컬럼을 지정하고 싶다면 by 옵션을 사용한다.
sort_df2 = new_df3.sort_values(by='c4', ascending=True)
print(f"{'c4 컬럼을 오름차순 정렬':-^50}")
print(sort_df2)

