import turtle
import time
import random

# Thiết lập tốc độ cập nhật màn hình
delay = 0.1

# Điểm số ban đầu
score = 0
high_score = 0

# 1. Khởi tạo cửa sổ game
wn = turtle.Screen()
wn.title("Trò chơi Rắn Săn Mồi - Spyder 6")
wn.bgcolor("black")
wn.setup(width=600, height=600)
wn.tracer(0) # Tắt cập nhật tự động để quản lý bằng vòng lặp

# 2. Đầu rắn
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("green")
head.penup()
head.goto(0,0)
head.direction = "stop"

# 3. Thức ăn cho rắn
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0,100)

# Danh sách chứa các đốt thân rắn
segments = []

# Bảng hiển thị điểm số
pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write("Điểm: 0  |  Kỷ lục: 0", align="center", font=("Arial", 24, "normal"))

# 4. Các hàm điều khiển hướng đi
def go_up():
    if head.direction != "down":
        head.direction = "up"

def go_down():
    if head.direction != "up":
        head.direction = "down"

def go_left():
    if head.direction != "right":
        head.direction = "left"

def go_right():
    if head.direction != "left":
        head.direction = "right"

def move():
    if head.direction == "up":
        y = head.ycor()
        head.sety(y + 20)

    if head.direction == "down":
        y = head.ycor()
        head.sety(y - 20)

    if head.direction == "left":
        x = head.xcor()
        head.setx(x - 20)

    if head.direction == "right":
        x = head.xcor()
        head.setx(x + 20)

# 5. Gán phím điều khiển từ bàn phím
wn.listen()
wn.onkeypress(go_up, "Up")
wn.onkeypress(go_down, "Down")
wn.onkeypress(go_left, "Left")
wn.onkeypress(go_right, "Right")

# Vòng lặp chính của trò chơi
while True:
    wn.update()

    # Kiểm tra va chạm với tường (Biên màn hình)
    if head.xcor() > 290 or head.xcor() < -290 or head.ycor() > 290 or head.ycor() < -290:
        time.sleep(1)
        head.goto(0,0)
        head.direction = "stop"
        
        # Ẩn các đốt thân cũ khi chơi lại
        for segment in segments:
            segment.goto(1000, 1000)
        segments.clear()
        
        # Reset điểm số
        score = 0
        delay = 0.1
        pen.clear()
        pen.write(f"Điểm: {score}  |  Kỷ lục: {high_score}", align="center", font=("Arial", 24, "normal"))

    # Kiểm tra ăn mồi thành công
    if head.distance(food) < 20:
        # Di chuyển mồi đến vị trí ngẫu nhiên
        x = random.randint(-14, 14) * 20
        y = random.randint(-14, 14) * 20
        food.goto(x, y)

        # Thêm một đốt thân mới cho rắn
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("light green")
        new_segment.penup()
        segments.append(new_segment)

        # Tăng tốc độ game một chút khi rắn dài hơn
        delay -= 0.003

        # Cập nhật điểm số
        score += 10
        if score > high_score:
            high_score = score
        
        pen.clear()
        pen.write(f"Điểm: {score}  |  Kỷ lục: {high_score}", align="center", font=("Arial", 24, "normal"))

    # Di chuyển các đốt thân theo đầu rắn (từ dưới lên)
    for index in range(len(segments)-1, 0, -1):
        x = segments[index-1].xcor()
        y = segments[index-1].ycor()
        segments[index].goto(x, y)

    # Đốt đầu tiên đi theo đầu rắn
    if len(segments) > 0:
        x = head.xcor()
        y = head.ycor()
        segments[0].goto(x, y)

    move()

    # Kiểm tra va chạm của đầu rắn với chính thân của nó
    for segment in segments:
        if segment.distance(head) < 20:
            time.sleep(1)
            head.goto(0,0)
            head.direction = "stop"
            
            for seg in segments:
                seg.goto(1000, 1000)
            segments.clear()
            
            score = 0
            delay = 0.1
            pen.clear()
            pen.write(f"Điểm: {score}  |  Kỷ lục: {high_score}", align="center", font=("Arial", 24, "normal"))

    time.sleep(delay)

wn.mainloop()
