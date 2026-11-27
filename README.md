# 🍜 SG 校园食堂大转盘（Hackathon 第 1 周练习项目）

一个用 **Python + Streamlit** 编写的新加坡大学生“今天吃什么”随机推荐小网页。

## 1. 本地如何运行

在 PowerShell 中进入本项目目录后执行：

```powershell
py -m streamlit run app.py
```

启动后在浏览器打开终端显示的网址（通常是 `http://localhost:8501`）。

## 2. 本项目对应的第 1 周 4 个核心概念

1. **页面结构与文本**：`st.set_page_config()`、`st.title()`、`st.subheader()`、`st.caption()`
2. **状态保存（`st.session_state`）**：记住当前抽中的档口、历史抽签记录、自己新增的私藏档口
3. **条件渲染与循环渲染**：
   - 没抽签前显示提示，抽中后显示结果卡片（`if / else`）
   - 用 `for` 循环把每次抽签记录一行行打印出来
4. **布局与手机适配**：`st.container(border=True)`、`st.columns()`

## 3. 上线公网步骤（下一步）

1. 安装 **Git** 并注册 **GitHub** 账号
2. 在本目录初始化并推送到 GitHub：
   - `git init`
   - `git add .`
   - `git commit -m "feat: add SG canteen roulette app"`
   - 绑定远程仓库并 `git push`
3. 登录 [Streamlit Community Cloud](https://share.streamlit.io/)，绑定 GitHub 仓库与 `app.py`，一键部署生成公网访问链接。
