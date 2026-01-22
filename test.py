import svgwrite

# Создаём новый SVG-документ
dwg = svgwrite.Drawing('example.svg', size=('200px', '150px'))

# Добавляем прямоугольник
dwg.add(dwg.rect(insert=(10, 10), size=('180px', '100px'), fill='lightblue', stroke='black'))

# Добавляем текст
dwg.add(dwg.text('Привет, SVG!', insert=(20, 50), font_size='20px', fill='black'))

# Сохраняем файл
dwg.save()