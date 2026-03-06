import requests
import json
import subprocess
import os
# GitHub配置
GITHUB_API_URL = "https://api.github.com/user/repos"
REPO_NAME = "ai-trading-interface"
REPO_DESCRIPTION = "AI智能增强版交易界面 - 智能分析、快速交易、持仓管理"
# 从环境变量获取GitHub Token
# 注意：实际使用时需要设置 GITHUB_TOKEN 环境变量
token = os.environ.get('GITHUB_TOKEN')
if not token:
    print("⚠️ 未找到GITHUB_TOKEN环境变量")
    print("\n💡 请提供GitHub Personal Access Token:")
    print("   1. 访问 https://github.com/settings/tokens")
    print("   2. 创建新的Token，勾选 'repo' 权限")
    print("   3. 将Token设置为环境变量 GITHUB_TOKEN")
    print("\n📝 或者，我可以帮您手动在GitHub上创建仓库，然后您提供仓库URL")
    utils.set_state(success=False, error="需要GitHub Token")
else:
    print(f"🔑 使用GitHub Token创建仓库: {REPO_NAME}\n")
    # 创建仓库的请求体
    repo_data = {
        "name": REPO_NAME,
        "description": REPO_DESCRIPTION,
        "private": False,
        "auto_init": False
    }
    # 发送请求
    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json"
    }
    response = requests.post(GITHUB_API_URL, json=repo_data, headers=headers)
    if response.status_code == 201:
        repo_info = response.json()
        print("✅ 仓库创建成功！\n")
        print(f"📦 仓库名称: {repo_info['name']}")
        print(f"🔗 仓库URL: {repo_info['html_url']}")
        print(f"📋 克隆URL: {repo_info['clone_url']}\n")
        # 添加远程仓库
        print("🔄 正在添加远程仓库...")
        result = subprocess.run(['git', 'remote', 'add', 'origin', repo_info['clone_url']], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ 远程仓库添加成功\n")
            # 推送代码
            print("📤 正在推送代码到GitHub...")
            result = subprocess.run(['git', 'push', '-u', 'origin', 'main'], 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                print("✅ 代码推送成功！\n")
                print(f"🎉 您的代码已成功推送到: {repo_info['html_url']}")
                utils.set_state(success=True, repo_url=repo_info['html_url'])
            else:
                print(f"❌ 推送失败: {result.stderr}")
                utils.set_state(success=False, error=result.stderr)
        else:
            print(f"❌ 添加远程仓库失败: {result.stderr}")
            utils.set_state(success=False, error=result.stderr)
    else:
        print(f"❌ 创建仓库失败: {response.status_code}")
        print(f"错误信息: {response.text}")
        utils.set_state(success=False, error=response.text)