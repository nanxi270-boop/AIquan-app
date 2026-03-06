import subprocess
print("🔍 检查Git配置...\n")
# 检查用户名
result = subprocess.run(['git', 'config', 'user.name'], capture_output=True, text=True)
if result.returncode == 0 and result.stdout.strip():
    print(f"✅ Git用户名: {result.stdout.strip()}")
else:
    print("⚠️ 未配置Git用户名")
# 检查邮箱
result = subprocess.run(['git', 'config', 'user.email'], capture_output=True, text=True)
if result.returncode == 0 and result.stdout.strip():
    print(f"✅ Git邮箱: {result.stdout.strip()}")
else:
    print("⚠️ 未配置Git邮箱")
print("\n💡 提示: 如果需要配置GitHub仓库，请提供以下信息:")
print("   1. GitHub Personal Access Token (PAT)")
print("   2. GitHub用户名")
print("   3. 仓库名称 (建议: ai-trading-interface)")
utils.set_state(success=True)