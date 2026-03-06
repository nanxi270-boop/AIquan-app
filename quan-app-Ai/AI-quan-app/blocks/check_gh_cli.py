import subprocess
print("🔍 检查GitHub CLI (gh)...\n")
result = subprocess.run(['gh', '--version'], capture_output=True, text=True)
if result.returncode == 0:
    print(f"✅ GitHub CLI已安装: {result.stdout.strip()}\n")
    # 检查登录状态
    print("🔐 检查GitHub登录状态...")
    result = subprocess.run(['gh', 'auth', 'status'], capture_output=True, text=True)
    if result.returncode == 0:
        print("✅ 已登录GitHub\n")
        print(result.stdout)
        utils.set_state(success=True, gh_available=True)
    else:
        print("⚠️ 未登录GitHub，需要先登录")
        print("💡 请运行: gh auth login")
        utils.set_state(success=False, error="未登录GitHub")
else:
    print("❌ GitHub CLI未安装")
    print("💡 请访问 https://cli.github.com/ 安装GitHub CLI")
    utils.set_state(success=False, error="GitHub CLI未安装")