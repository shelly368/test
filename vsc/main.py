import database
import survey

while True:
    print(database.Goal[:])

    choAS = input("목표를선택해주세요")

    if choAS == "새목표":
        print("새목표를입려해주세요.")
        NewGoal = input()

        database.Goal.append(NewGoal)

    elif choAS == database.goal1:
      print("환영합니다. 오늘의 기록을 시작하겠습니다")
      FTnum = survey.survey()
      break

rlt = input("결과를 보시겠습니까? Y or N")
if rlt == "Y":
    print("요소1")
    print(FTnum[0])
    print("요소2")
    print(FTnum[1])
    print("요소3")
    print(FTnum[2])

#위 점수가 데이터파일에 저장되어야함
#or 목표추가하면 데이터파일에 저장되어야함ㅠ 
