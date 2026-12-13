# iphone-privacy-review · iPhone 隱私自查

輸入已人工檢查的類別，列出剩餘項目。可用類別為 photos、location、mic、camera、sharing。無參數時顯示全部。只提供自查清單，無法掃描手機或判定是否遭追蹤。

## Python 3.11+ · 離線使用

在乾淨的專案目錄執行以下示例。無須安裝套件。

```sh
python3 tool.py photos location mic camera
# 檢查共享相簿與位置分享對象
python3 -m unittest
```

歡迎提交附測試的改進。請使用虛構資料，勿提交個人資訊、客戶檔案、金鑰或實際輸出。

ISC License
