import os
import base64
from datetime import datetime
from github import Github
from openai import OpenAI

def run(context):
    repo_info = context["repo"]
    pr_info = context["pull_request"]

    github_token = os.getenv("GITHUB_TOKEN")
    openai_key = os.getenv("OPENAI_API_KEY")

    gh = Github(github_token)
    client = OpenAI(api_key=openai_key)

    repo = gh.get_repo(f"{repo_info['owner']}/{repo_info['repo']}")
    pr = repo.get_pull(pr_info["number"])

    # --- Tóm tắt bằng AI ---
    prompt = f"Tóm tắt ngắn gọn thay đổi từ Pull Request:\nTiêu đề: {pr.title}\nNội dung: {pr.body}"

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "Bạn là agent tạo release note ngắn gọn."},
            {"role": "user", "content": prompt},
        ],
    )

    note = response.choices[0].message.content.strip()

    # --- Lấy file CHANGELOG.md ---
    changelog_path = "CHANGELOG.md"
    try:
        file = repo.get_contents(changelog_path)
        old_content = base64.b64decode(file.content).decode("utf-8")
        sha = file.sha
    except Exception:
        old_content = ""
        sha = None

    new_entry = f"\n## {datetime.now().strftime('%Y-%m-%d')}\n- {note}\n"
    new_content = new_entry + old_content

    if sha:
        repo.update_file(
            changelog_path,
            f"chore: update changelog for PR #{pr.number}",
            new_content,
            sha
        )
    else:
        repo.create_file(
            changelog_path,
            f"chore: add changelog with PR #{pr.number}",
            new_content
        )

    print("✅ Release note updated!")
