

# Python 教學目錄查詢器

## 專案介紹

使用 Python Tkinter 製作圖形化操作介面，
透過 Requests 讀取 Python 官方教學網頁，
並使用 Beautiful Soup 4 和正規表示式取得章節資料。

## 程式功能

1. 輸入想讀取的章節數量，預設為 5 筆。
2. 顯示主章節的編號、名稱及連結。
3. 顯示實際讀取的章節筆數。
4. 開啟 Python 官方教學網頁。
5. 處理輸入錯誤及網頁讀取失敗的情況。
6. 重設輸入框、結果區及狀態文字。

## 建立虛擬環境

```bash
python -m venv env
```

## 啟用虛擬環境

Windows PowerShell：

```powershell
.\env\Scripts\Activate.ps1
```

## 安裝套件

```bash
pip install -r requirements.txt
```

## 執行方式

```bash
python app.py
```

## 資料來源

[Python 3.12 官方教學（繁體中文）](https://docs.python.org/zh-tw/3.12/tutorial/index.html)

