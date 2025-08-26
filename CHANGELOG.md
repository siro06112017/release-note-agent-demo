# 📝 Blog Post Agent Demo

Agent này tự động tạo **bài post mới** trong repo (folder `posts/`) bằng OpenAI API.  
Mỗi khi chạy workflow, một file `.md` mới sẽ được thêm.

## Cách dùng
1. Push repo này lên GitHub
2. Vào **Settings > Secrets and variables > Actions**
   - Thêm `OPENAI_API_KEY` = API key OpenAI của bạn
3. Vào tab **Actions**, chạy workflow `Create Blog Post`
4. Một file mới sẽ xuất hiện trong `posts/` 🎉
