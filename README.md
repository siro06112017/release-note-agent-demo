# 🚀 Release Note Agent Demo

Demo custom GitHub AI Agent bằng Python.  
Agent này sẽ tự động cập nhật `CHANGELOG.md` khi bạn merge Pull Request.

## Cách dùng
1. Push repo này lên GitHub (đã được script làm sẵn)
2. Vào **Settings > Secrets and variables > Actions** của repo
   - Thêm `OPENAI_API_KEY` với API key OpenAI của bạn
3. Tạo một Pull Request và merge
4. Agent sẽ chạy và cập nhật file `CHANGELOG.md`
