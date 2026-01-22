# [v] Одного пятна
# [ ] Двух пятен
# [ ] Вырезка в пятне
# [ ] Сглаживание

import svgwrite
import cv2
from PIL import Image
import time
import numpy as np


def getPaatern(arr, x, y):
    # pttern = [
    #     arr[x-1][y-1], arr[x][y-1], arr[x+1][y-1],
    #     arr[x-1][y], arr[x][y], arr[x+1][y],
    #     arr[x-1][y+1], arr[x][y+1], arr[x+1][y+1],
    #     ]
    arr = np.array(arr)  # Преобразуем в numpy-array, если ещё не
    pattern = arr[max(0, y-1):y+2, max(0, x-1):x+2]

    temples = np.array([
            [
                [0, 0, 0],
                [0, 1, 1],
                [0, 1, 1]
            ],
            [
                [0, 0, 0],
                [1, 1, 0],
                [1, 1, 0]
            ],
            [
                [0, 1, 1],
                [0, 1, 1],
                [0, 0, 0]
            ],
            [
                [1, 1, 0],
                [1, 1, 0],
                [0, 0, 0]
            ],
            [
                [1, 1, 1],
                [1, 0, 0],
                [1, 0, 0]
            ],
            [
                [1, 1, 1],
                [0, 0, 1],
                [0, 0, 1]
            ],
            [
                [1, 0, 0],
                [1, 0, 0],
                [1, 1, 1]
            ],
            [
                [0, 0, 1],
                [0, 0, 1],
                [1, 1, 1]
            ],
            [
                [1, 1, 0],
                [1, 0, 0],
                [0, 0, 0]
            ],
            [
                [0, 1, 1],
                [0, 0, 1],
                [0, 0, 0]
            ],
            [
                [0, 0, 0],
                [1, 0, 0],
                [1, 1, 0]
            ],
            [
                [0, 0, 0],
                [0, 0, 1],
                [0, 1, 1]
            ]

        ])

    for item in temples:
        if np.array_equal(pattern, item):
            # print(item)
            return True

    return False


def getNewPaatern(arr, y, x):
    # pttern = [
    #     arr[x-1][y-1], arr[x][y-1], arr[x+1][y-1],
    #     arr[x-1][y], arr[x][y], arr[x+1][y],
    #     arr[x-1][y+1], arr[x][y+1], arr[x+1][y+1],
    #     ]

    arr = np.array(arr)  # Преобразуем в numpy-array, если ещё не
    pattern = arr[max(0, y-1):y+2, max(0, x-1):x+2]
    # print(x, y)
    # print(pattern)

    temples = np.array([
            # гнраницы
            [
                [0, 0, 0],
                [1, 1, 1],
                [1, 1, 1]
            ],
            [
                [1, 1, 0],
                [1, 1, 0],
                [1, 1, 0]
            ],
            [
                [1, 1, 1],
                [1, 1, 1],
                [0, 0, 0]
            ],
            [
                [0, 1, 1],
                [0, 1, 1],
                [0, 1, 1]
            ],
            # Углы
            [
                [0, 0, 0],
                [0, 1, 1],
                [0, 1, 1]
            ],
            [
                [0, 0, 0],
                [1, 1, 0],
                [1, 1, 0]
            ],
            [
                [1, 1, 0],
                [1, 1, 0],
                [0, 0, 0]
            ],
            [
                [0, 1, 1],
                [0, 1, 1],
                [0, 0, 0]
            ],
            # Скосы
            [
                [0, 0, 1],
                [0, 1, 1],
                [1, 1, 1]
            ],
            [
                [1, 0, 0],
                [1, 1, 0],
                [1, 1, 1]
            ],
            [
                [1, 1, 1],
                [1, 1, 0],
                [1, 0, 0]
            ],
            [
                [1, 1, 1],
                [0, 1, 1],
                [0, 0, 1]
            ],
            # плавные скосы
            [
                [0, 0, 0],
                [0, 1, 1],
                [1, 1, 1]
            ],
            [
                [0, 0, 0],
                [1, 1, 0],
                [1, 1, 1]
            ],
            [
                [1, 1, 1],
                [1, 1, 0],
                [0, 0, 0]
            ],
            [
                [1, 1, 1],
                [0, 1, 1],
                [0, 0, 0]
            ], 
            # --------
            [
                [0, 0, 1],
                [0, 1, 1],
                [0, 1, 1]
            ],
            [
                [1, 0, 0],
                [1, 1, 0],
                [1, 1, 0]
            ],
            [
                [1, 1, 0],
                [1, 1, 0],
                [1, 0, 0]
            ],
            [
                [0, 1, 1],
                [0, 1, 1],
                [0, 0, 1]
            ],
            


        ])

    for item in temples:
        if np.array_equal(pattern, item):
            # print(item)
            return True
        # else:
        #     print(pattern)

    return False


def trace_boundary(matrix, start_x, start_y):
    """
    Трассировка границы на бинарной матрице.
    matrix: 2D-массив (0 — фон, 1 — граница/объект).
    start_x, start_y: координаты стартовой точки на границе.
    """
    # Направления: право, право-низ, вниз, влево, вверх (по часовой стрелке)
    directions = [(0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1), (-1, 0), (-1, 1)]
    current_dir = 0  # Начальное направление: вправо
    x, y = start_x, start_y
    print(x, y)
    boundary = [(y, x)]
    count = 0
    message = ''

    while True:
        # Проверяем соседние пиксели по часовой стрелке
        for i in range(8):

            new_dir = (current_dir + i) % 8
            dx, dy = directions[new_dir]

            new_x, new_y = x + dx, y + dy

            if len(boundary)>1 and new_x == start_x and new_y == start_y:
                boundary.append((y, x))
                return boundary

            message = str(len(boundary))
            # print(matrix[new_x][new_y])

            # Проверяем границы матрицы
            if 0 <= new_x < len(matrix) and 0 <= new_y < len(matrix[0]):
                

                if matrix[new_x][new_y] == 1:  # Нашли границу
                    count += 1
                    print(count, ' - точек ', new_x, new_y, new_dir, message, end='\r')
                    time.sleep(0.03)
                    x, y = new_x, new_y
                    current_dir = (new_dir + 6) % 8  # Поворот направо на 90 градусов
                    boundary.append((y, x))
                    break

            # if matrix[new_x][new_y] == 1 and getNewPaatern(matrix, new_x, new_y):  # Нашли границу
            #     count += 1
            #     print(count, ' - точек ', new_x, new_y, new_dir, message, end='\r')
            #     time.sleep(0.3)
            #     x, y = new_x, new_y
            #     # current_dir = (new_dir + 1) % 7  # Поворот направо
            #     current_dir = new_dir
            #     boundary.append((x, y))
            #     break

        else:
            print(getNewPaatern(matrix, new_x, new_y))
            # Если не нашли границу, возвращаемся к стартовой точке
            print('граница не найдена')
            break
    boundary.append((y, x))
    return boundary

print( not np.array_equal(np.array([255, 0, 255]), np.array([255, 255, 255])) )

start_time = time.time()

dots_list = []
tmp_arr = []
# image = Image.open("input.png")
# print(image.size)
image = cv2.imread("input.png")
test_arr = []
start_cord_flag = True
start_cord = (0,0)
# print(image)

for x, row in enumerate(image):
    tmp_arr.append([])
    test_arr.append([''])
    for y, pixel in enumerate(row):
        if np.array_equal(pixel, np.array([0, 0, 0]) ):
            if start_cord_flag:
                start_cord = (x, y)
            tmp_arr[x].append(1)
            test_arr[x][0] += '1'          
        else:
            tmp_arr[x].append(0)
            test_arr[x][0] += '0'


dwg = svgwrite.Drawing('polyline.svg', size=('100px', '100px'))

for item in test_arr:
    print(item)

print(start_cord)
dots_list = trace_boundary(tmp_arr, 19, 38)
dots_list.append((38, 19))

print(tmp_arr[19][36])
print(dots_list)
# dots_list = [(10, 10), (100, 10), (100, 100), (10, 100), (10, 10)]
# for x, row in enumerate(tmp_arr):
#     # print(x)
#     for y, col in enumerate(row):

#         if col == 1 and getPaatern(tmp_arr, x, y):
#             print('----') 
#             dots_list.append((x, y))

# Добавляем ломаную линию: список точек (x1,y1 x2,y2 ...)
dwg.add(dwg.polyline(
    points=dots_list,
    stroke='black',
    fill='lightblue',  # без заливки
    stroke_width=2
))

dwg.save()
print("потрачено: "+str(time.time()-start_time)+" сек.")
