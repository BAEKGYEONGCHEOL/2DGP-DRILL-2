from pico2d import *
import math

#그림 창 열기
open_canvas()

#사각형, 원 방향으로 움직였는지 확인 여부 변수
rectangle = True
circle = False

#이미지 불러오기
grass = load_image('grass.png')
character = load_image('character.png')

#캐릭터 좌표
x = 400
y = 90

#원의 중심과 반지름
cx = 400
cy = 325
r = 235

#원으로 움직이기!!!
while(True):
    if(rectangle):
        while (x < 780):
            clear_canvas()
            grass.draw_now(400, 30)
            character.draw_now(x, y)
            update_canvas()
            x = x + 2
            delay(0.01)
        while (y < 560):
            clear_canvas()
            grass.draw_now(400, 30)
            character.draw_now(x, y)
            update_canvas()
            y = y + 2
            delay(0.01)
        while (x > 20):
            clear_canvas()
            grass.draw_now(400, 30)
            character.draw_now(x, y)
            update_canvas()
            x = x - 2
            delay(0.01)
        while (y > 90):
            clear_canvas()
            grass.draw_now(400, 30)
            character.draw_now(x, y)
            update_canvas()
            y = y - 2
            delay(0.01)
        while(x < 400):
            clear_canvas()
            grass.draw_now(400, 30)
            character.draw_now(x, y)
            update_canvas()
            x = x + 2
            delay(0.01)
        #다시 돌아올 시 원으로 움직이기 실행!!!
        if (x == 400 and y == 90):
            rectangle = False
            circle = True

    elif(circle):
        #for 문으로 각도를 2도씩 증가시키며 원으로 움직이게 하기!!!
        #현재 플레이어의 기본 각도는 270도이므로 630도까지 한 바퀴 돌도록 설정!
        for rad in range(270, 630, 2):
            radian = math.radians(rad)
            x = cx + r * math.cos(radian)
            y = cy + r * math.sin(radian)
            clear_canvas()
            grass.draw_now(400, 30)
            character.draw_now(x, y)
            delay(0.01)

        rectangle = True
        circle = False

#그림 창 닫기
close_canvas()