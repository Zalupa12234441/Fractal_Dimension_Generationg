import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Button


width, height = 800, 600    
max_iter = 100            
x_min, x_max = -2.5, 1.0     
y_min, y_max = -1.5, 1.5      

# Параметры генерации
def mandelbrot(c, max_iter):
    z = 0
    for n in range(max_iter):
        if abs(z) > 2:
            return n
        z = z*z + c
    return max_iter

# Генерация фрактала
def generate_fractal(x_min, x_max, y_min, y_max, width, height, max_iter):
    image = np.zeros((height, width))
    for x in range(width):
        for y in range(height):
            re = x * (x_max - x_min) / width + x_min
            im = y * (y_max - y_min) / height + y_min
            c = complex(re, im)
            image[y, x] = mandelbrot(c, max_iter)
    return image

# Визуализация
def plot_fractal(x_min, x_max, y_min, y_max, width=800, height=600, max_iter=100):
    image = generate_fractal(x_min, x_max, y_min, y_max, width, height, max_iter)
    plt.figure(figsize=(10, 8))
    plt.imshow(image, extent=[x_min, x_max, y_min, y_max], cmap='hot', origin='lower')
    plt.colorbar(label="Iterations")
    plt.title("Фрактал Мандельброта (дynamically zoomed)")
    plt.xlabel("Re(z)")
    plt.ylabel("Im(z)")
    plt.axis('equal')
    plt.tight_layout()
    plt.show()

# Основной цикл
def interactive_zoom():
    x_center = -0.5  # Начальная точка
    y_center = 0
    zoom_level = 1.0

    print("Используйте команды:")
    print("- 'z' — приближение")
    print("- 'd' — удаление")
    print("- 'q' — выход")

    while True:
        # Границы
        half_w = zoom_level * 3.5
        half_h = zoom_level * 2.0

        x_min, x_max = x_center - half_w, x_center + half_w
        y_min, y_max = y_center - half_h, y_center + half_h

        print(f"Текущая область: [{x_min:.3f}, {x_max:.3f}] x [{y_min:.3f}, {y_max:.3f}]")

        # Управление детализацией
        iter_depth = int(100 * (zoom_level ** 0.7)) 

        plot_fractal(x_min, x_max, y_min, y_max, width=800, height=600, max_iter=iter_depth)

        cmd = input("Введите команду: ").strip().lower()
        
        if cmd == 'q':
            break
        elif cmd == 'z':  # Приближение 
            zoom_level /= 1.5
        elif cmd == 'd':  # Отдаление
            zoom_level *= 1.5

# === Запуск === #
if __name__ == "__main__":
    interactive_zoom()
