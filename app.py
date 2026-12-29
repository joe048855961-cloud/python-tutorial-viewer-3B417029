

import re
import tkinter as tk
import webbrowser
from tkinter.scrolledtext import ScrolledText

import requests
from bs4 import BeautifulSoup

URL = "https://docs.python.org/zh-tw/3.12/tutorial/index.html"


def fetch_html() -> str:
    """下載 Python 官方教學網頁並回傳 HTML 文字。"""
    response = requests.get(URL, timeout=5)
    response.raise_for_status()
    response.encoding = "utf-8"

    return response.text


def parse_chapters(html: str, count: int) -> list[str]:
    """解析 HTML 並回傳指定筆數的主章節資料。"""
    soup = BeautifulSoup(html, "lxml")
    chapters = []

    section = soup.find("section", id="the-python-tutorial")

    if section is None:
        return chapters

    items = section.find_all("li", class_="toctree-l1")

    for item in items:
        link = item.find("a")

        if link is None:
            continue

        href = link.get("href")

        # 略過沒有連結或連結為空白的項目
        if href is None or href.strip() == "":
            continue

        title = link.get_text(strip=True)

        # 拆出主章節的編號與名稱
        match = re.search(r"^(\d+)\.\s+(.+)$", title)

        if match is None:
            continue

        number = match.group(1)
        name = match.group(2)

        chapter = f"第 {number} 章　{name}｜{href}"
        chapters.append(chapter)

        # 達到指定筆數後停止迴圈
        if len(chapters) >= count:
            break

    return chapters


def open_website() -> None:
    """使用預設瀏覽器開啟 Python 官方教學網頁。"""
    webbrowser.open(URL)


def read_chapters() -> None:
    """檢查輸入數量、讀取網頁並更新章節結果。"""
    value = entry.get().strip()

    # 留白時使用預設值 5
    if value == "":
        count = 5
    else:
        try:
            count = int(value)
        except ValueError:
            status_label.config(text="請輸入大於 0 的整數。")
            return

    if count <= 0:
        status_label.config(text="請輸入大於 0 的整數。")
        return

    # 避免輸入錯誤時清除原有的查詢結果
    result_text.delete("1.0", "end")

    try:
        html = fetch_html()
    except requests.exceptions.RequestException:
        status_label.config(
            text="無法讀取網頁，請確認網路和網址。"
        )
        return

    chapters = parse_chapters(html, count)

    if len(chapters) == 0:
        status_label.config(text="找不到章節資料。")
        return

    for chapter in chapters:
        result_text.insert("end", chapter + "\n")

    status_label.config(
        text=f"已讀取 {len(chapters)} 筆章節。"
    )


def reset_form() -> None:
    """恢復預設章節數量、清空結果並重設狀態。"""
    entry.delete(0, "end")
    entry.insert(0, "5")

    result_text.delete("1.0", "end")
    status_label.config(text="尚未讀取。")


root = tk.Tk()
root.title("Python 教學目錄查詢器")
root.geometry("540x360")
root.minsize(450, 240)

# 設定三區高度比例為 1：4：1
root.rowconfigure(0, weight=1, uniform="area")
root.rowconfigure(1, weight=4, uniform="area")
root.rowconfigure(2, weight=1, uniform="area")
root.columnconfigure(0, weight=1)

# 上方操作區
top_frame = tk.Frame(root)
top_frame.grid(row=0, column=0, sticky="nsew", padx=10)

# 讓三顆按鈕維持等寬
top_frame.columnconfigure(2, weight=1, uniform="button")
top_frame.columnconfigure(3, weight=1, uniform="button")
top_frame.columnconfigure(4, weight=1, uniform="button")
top_frame.rowconfigure(0, weight=1)

count_label = tk.Label(top_frame, text="章節數量")
count_label.grid(row=0, column=0, padx=5)

entry = tk.Entry(top_frame, width=5)
entry.grid(row=0, column=1, padx=5)
entry.insert(0, "5")

open_button = tk.Button(
    top_frame,
    text="開啟網頁",
    bg="#E0F2FE",
    command=open_website
)
open_button.grid(row=0, column=2, sticky="ew", padx=5)

read_button = tk.Button(
    top_frame,
    text="讀取章節",
    bg="#1D4ED8",
    fg="white",
    command=read_chapters
)
read_button.grid(row=0, column=3, sticky="ew", padx=5)

reset_button = tk.Button(
    top_frame,
    text="重設",
    bg="#FFEDD5",
    command=reset_form
)
reset_button.grid(row=0, column=4, sticky="ew", padx=5)

# 中間結果區
result_text = ScrolledText(root, wrap="word")
result_text.grid(
    row=1,
    column=0,
    sticky="nsew",
    padx=10,
    pady=5
)

# 下方狀態區
status_label = tk.Label(
    root,
    text="尚未讀取。",
    anchor="w"
)
status_label.grid(
    row=2,
    column=0,
    sticky="nsew",
    padx=10
)

root.mainloop()
