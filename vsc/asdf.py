def survey():
    print("내가 원하는 목표를 한 문장으로 설명할 수 있다.")
    ans1 = input()
    print("다음 행동이 무엇인지 알고 있다.")
    ans2 = input()
    print("목표 달성 경로가 명확하다.")
    ans3 = input()
    print("이 목표는 나에게 의미가 있다.")
    ans4 = input()
    print("달성했을 때 삶이 좋아질 것 같다.")
    ans5 = input()
    print("남이 아니라 내가 원해서 하는 목표다.")
    ans6 = input()
    print("노력하면 성공할 수 있다고 생각한다.")
    ans7 = input()
    print("필요한 능력을 갖출 수 있다.")
    ans8 = input()
    print("실패하더라도 다시 시도할 수 있다.")
    ans9 = input()
    
    Factor1 = int(ans1) + int(ans2) + int(ans3)
    Factor2 = int(ans4) + int(ans5) + int(ans6)
    Factor3 = int(ans7) + int(ans8) + int(ans9)
    
    return Factor1, Factor2, Factor3
    
    
lol = (survey())
print(lol[0])
