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

## 3. 核心概念对应

### 第 1 周：Streamlit 基础与 Git
1. **页面结构与文本**：`st.set_page_config()`、`st.title()`、`st.subheader()`、`st.caption()`
2. **状态保存（`st.session_state`）**：记住当前抽中的档口、历史抽签记录、自己新增的私藏档口、AI 推荐记录
3. **条件渲染与循环渲染**：抽签前后状态切换（`if / else`）、`for` 循环展示历史记录
4. **布局与手机适配**：`st.container(border=True)`、`st.columns()`、`st.tabs()`

### 第 2 周：接入 Gemini AI
1. **安全读取密钥**：通过 `st.secrets["GEMINI_API_KEY"]`（或环境变量）读取 Key，绝不硬编码在代码里
2. **调用 `google-genai` Interactions API**：使用 `genai.Client(api_key=...)` 和 `client.interactions.create(model="gemini-4-hydrogen", ...)`
3. **多模态（图文）输入与体验打磨**：支持可选上传食物/菜单照片（Base64 编码），配合 `st.spinner()` 加载动画和 `st.error()` 错误提示

## 4. 部署到 Streamlit Community Cloud（公网访问）

1. 在本地用 Git 提交并推送到 GitHub：
   ```powershell
   git status
   git add .
   git commit -m "feat: add Gemini AI food advisor"
   git push
   ```
2. 打开 [Streamlit Community Cloud](https://share.streamlit.io/) 对应应用的 **Settings → Secrets**，填入：
   ```toml
   GEMINI_API_KEY = "你的真实Gemini_API_Key"
   ```
3. 保存后刷新公网网址即可使用 AI 美食军师。
