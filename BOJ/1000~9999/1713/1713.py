# 사진틀 꽉 찼으면 추천 수 가장 적은 학생 사진 삭제 후 그 자리에 새로운 사진 추가
# 추천 수 가장 적은 학생이 두 명이라면 그 중 오래된 사진 삭제

import sys

# sys.stdin = open("in.txt","r")
read = sys.stdin.readline

n = int(read())
rec_cnt = int(read()) # recommend count
rec_list = list(map(int, read().split()))

pictures = [] # 사진틀에 들어가는 학생번호 저장
info = dict() # info[i] : (추천 수, 사진틀에 추가된 시점)


for i in range(len(rec_list)):
    sid = rec_list[i]

    # print("pictures : ", pictures)
    # print("info: ", info)

    if sid in pictures: # 해당 학생이 사진틀에 있으면
        info[sid] = (info[sid][0]+1, info[sid][1]) # 추천 수만 1 늘리고 추가된 시점은 그대로
    else: # 해당 학생이 사진틀에 없으면
        # 사진틀 자리 꽉 찬 경우
        if len(pictures) >= n:
            # 추천 수, 추가된 시점 작은 학생 찾기
            # print("list : ", list(info.items()))
            find = sorted(list(info.items()), key=lambda x:(x[1][0],x[1][1]))[0][0]
            # print("find: ", find)
            # 삭제
            pictures.remove(find) # 사진틀 삭제
            info.pop(find) #info 에서 삭제
        # 사진틀에 현재 학생 추가
        pictures.append(sid)
        info[sid] = (1, i)

print(*sorted(pictures))


    

    