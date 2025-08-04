import qrcode  # Импортируем библиотеку для генерации QR-кодов
import tkinter as tk  # Импортируем tkinter для создания графического интерфейса
from tkinter import filedialog, messagebox  # Импортируем диалоговые окна для выбора файла и сообщений

def generate_qr():
    data = entry.get()  # Получаем текст, введённый пользователем
    if not data:
        messagebox.showwarning("Ошибка", "Введите данные для кодирования!")  # Если поле пустое — предупреждение
        return
    img = qrcode.make(data)  # Генерируем QR-код на основе введённых данных
    file_path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG files", "*.png")])  # Открываем диалог для выбора места сохранения файла
    if file_path:
        img.save(file_path)  # Сохраняем изображение QR-кода в выбранный файл
        messagebox.showinfo("Успех", f"QR-код сохранен в {file_path}")  # Показываем сообщение об успешном сохранении

root = tk.Tk()  # Создаём главное окно приложения
root.title("Генератор QR-кодов")  # Устанавливаем заголовок окна

tk.Label(root, text="Введите данные для QR-кода:").pack(padx=10, pady=5)  # Добавляем текстовую метку с инструкцией
entry = tk.Entry(root, width=40)  # Создаём поле для ввода данных
entry.pack(padx=10, pady=5)  # Размещаем поле ввода на окне

tk.Button(root, text="Сгенерировать и сохранить QR-код", command=generate_qr).pack(padx=10, pady=10)  # Кнопка для запуска генерации QR-кода

root.mainloop()  # Запускаем главный цикл обработки событий