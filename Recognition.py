import cv2  # Импортируем OpenCV для работы с видео и изображением
from pyzbar import pyzbar  # Импортируем pyzbar для распознавания QR-кодов

def main():
    cap = cv2.VideoCapture(0)  # Открываем первую доступную веб-камеру (обычно 0)

    while True:
        ret, frame = cap.read()  # Считываем кадр с камеры
        if not ret:
            break  # Если не удалось считать — выходим из цикла

        decoded_objects = pyzbar.decode(frame)  # Распознаём QR-коды на кадре

        for obj in decoded_objects:
            # Рисуем прямоугольник вокруг QR-кода
            (x, y, w, h) = obj.rect
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            # Извлекаем и отображаем данные QR-кода
            qr_data = obj.data.decode("utf-8")
            cv2.putText(frame, qr_data, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 0, 0), 2)
            print(f"QR Data: {qr_data}")

        cv2.imshow("QR Code Reader", frame)  # Показываем кадр

        # Выход по клавише 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()  # Освобождаем камеру
    cv2.destroyAllWindows()  # Закрываем все окна

if __name__ == "__main__":
    main()