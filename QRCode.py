import cv2
import qrcode
import tkinter as tk
from tkinter import messagebox

# -------- QR SCANNER --------
def scan_qr():
    cap = cv2.VideoCapture(0)
    detector = cv2.QRCodeDetector()

    while True:
        _, frame = cap.read()
        data, bbox, _ = detector.detectAndDecode(frame)

        if data:
            messagebox.showinfo("QR Code Result", data)
            break

        cv2.imshow("QR Code Scanner", frame)

        if cv2.waitKey(1) == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()

# -------- QR GENERATOR --------
def generate_qr():
    text = entry.get()

    if text == "":
        messagebox.showwarning("Warning", "Enter text to generate QR code")
        return

    qr = qrcode.make(text)
    qr.save("my_qr.png")

    messagebox.showinfo("Success", "QR Code saved as my_qr.png")

# -------- GUI --------
root = tk.Tk()
root.title("QR Code App")
root.geometry("300x200")

label = tk.Label(root, text="Enter Text for QR Code")
label.pack(pady=5)

entry = tk.Entry(root, width=30)
entry.pack(pady=5)

generate_btn = tk.Button(root, text="Generate QR Code", command=generate_qr)
generate_btn.pack(pady=5)

scan_btn = tk.Button(root, text="Scan QR Code", command=scan_qr)
scan_btn.pack(pady=5)

root.mainloop()
