import tkinter as tk
import pygame

num1 = 0
num2 = 0
product = 0

def calculate_product():
    global num1, num2, product
    try:
        num1 = int(entry1.get())
        num2 = int(entry2.get())
        product = num1 * num2
        root.destroy()
    except:
        result_box.delete("1.0", tk.END)
        result_box.insert(tk.END, "Invalid Input")

root = tk.Tk()
root.title("Getting Started with Widgets")
root.geometry("400x300")
root.config(bg="#dbeafe")

label_info = tk.Label(
    root,
    text="This application calculates the product of two numbers",
    bg="#dbeafe",
    font=("Arial", 12)
)
label_info.pack(pady=10)

label1 = tk.Label(root, text="Enter First Number:", bg="#dbeafe")
label1.pack()
entry1 = tk.Entry(root)
entry1.pack()

label2 = tk.Label(root, text="Enter Second Number:", bg="#dbeafe")
label2.pack()
entry2 = tk.Entry(root)
entry2.pack()

btn = tk.Button(root, text="Calculate Product", command=calculate_product)
btn.pack(pady=10)

result_box = tk.Text(root, height=1, width=20)
result_box.pack()

root.mainloop()

pygame.init()

WIDTH, HEIGHT = 400, 300
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Here's the Product")

font = pygame.font.SysFont("Arial", 32)

running = True
while running:
    screen.fill((255, 255, 255))

    text = font.render(f"Product = {product}", True, (0, 0, 255))
    rect = text.get_rect(center=(WIDTH//2, HEIGHT//2))
    screen.blit(text, rect)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.update()

pygame.quit()