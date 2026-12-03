# 🍜 SG 校园食堂大转盘 + 🤖 AI 美食军师（Hackathon 第 1–2 周项目）

一个用 **Python + Streamlit + Gemini API (`google-genai`)** 编写的新加坡大学生“今天吃什么”随机推荐与 AI 美食顾问应用。

## 1. 本地配置 API Key（第 2 周新增）

1. 打开 `D:\Python\Training\.streamlit\secrets.toml`（已配置在 `.gitignore` 中，**不会被提交到 GitHub**）。
2. 把里面的 `"在这里粘贴你的Gemini_API_Key"` 替换成你在 Google AI Studio 拿到的真实 Key：
   ```toml
   GEMINI_API_KEY = "AIzaSy..."
   ```

## 2. 本地如何运行

在 PowerShell 中进入本项目目录后执行：

```powershell
py -m streamlit run app.py
```

启动后在浏览器打开终端显示的网址（通常是 `http://localhost:8501`）。
