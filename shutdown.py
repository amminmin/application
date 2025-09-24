import tkinter as tk
from tkinter import messagebox
import os
import platform

def schedule_shutdown(minutes):
    seconds = minutes * 60
    system = platform.system()
    
    try:
        if system == "Windows":
            os.system(f"shutdown /s /t {seconds}")
        elif system == "Linux" or system == "Darwin":  # Linux 或 macOS
            os.system(f"sudo shutdown -h +{minutes}")
        else:
            messagebox.showerror("错误", f"系统 {system} 暂不支持自动关机")
            return
        messagebox.showinfo("已设置", f"电脑将在 {minutes} 分钟后关机！")
    except Exception as e:
        messagebox.showerror("错误", str(e))

def cancel_shutdown():
    system = platform.system()
    try:
        if system == "Windows":
            os.system("shutdown /a")
        elif system == "Linux" or system == "Darwin":
            os.system("sudo shutdown -c")
        else:
            messagebox.showerror("错误", f"系统 {system} 暂不支持取消关机")
            return
        messagebox.showinfo("已取消", "已取消定时关机！")
    except Exception as e:
        messagebox.showerror("错误", str(e))

# 创建主窗口
root = tk.Tk()
root.title("自动关机")
root.geometry("300x250")

label = tk.Label(root, text="选择关机时间：", font=("Arial", 12))
label.pack(pady=10)

# 创建关机时间按钮
for minutes in [30, 45, 60, 90]:
    btn = tk.Button(root, text=f"{minutes} 分钟", width=20, command=lambda m=minutes: schedule_shutdown(m))
    btn.pack(pady=5)

# 取消关机按钮
btn_cancel = tk.Button(root, text="取消定时关机", width=20, fg="red", command=cancel_shutdown)
btn_cancel.pack(pady=15)

root.mainloop()
