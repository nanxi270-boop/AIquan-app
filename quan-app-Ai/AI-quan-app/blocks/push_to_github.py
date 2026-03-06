import subprocess
import os
print("=" * 60)
print("📤 推送代码到GitHub")
print("=" * 60)
# GitHub仓库URL
repo_url = "https://github.com/nanxi270-boop/AIis-available..git"
print(f"\n🎯 目标仓库: {repo_url}")
# 检查当前Git状态
print("\n📊 检查Git状态...")
result = subprocess.run(['git', 'status'], capture_output=True, text=True)
print(result.stdout)
# 添加所有文件到暂存区
print("\n➕ 添加文件到暂存区...")
result = subprocess.run(['git', 'add', '.'], capture_output=True, text=True)
if result.returncode == 0:
    print("✅ 文件已添加")
else:
    print(f"⚠️ 添加结果: {result.stderr}")
# 提交更改
print("\n💾 提交更改...")
result = subprocess.run(['git', 'commit', '-m', 'Initial commit: AI智能增强版交易界面'], 
                       capture_output=True, text=True)
if result.returncode == 0 or "nothing to commit" in result.stdout:
    print("✅ 提交完成")
    print(result.stdout)
else:
    print(f"ℹ️ 提交信息: {result.stdout}")
    print(f"⚠️ 错误信息: {result.stderr}")
# 检查远程仓库
print("\n🔗 检查远程仓库配置...")
result = subprocess.run(['git', 'remote', '-v'], capture_output=True, text=True)
if result.stdout.strip():
    print("现有远程仓库:")
    print(result.stdout)
    # 移除现有的origin
    print("\n🗑️ 移除现有远程仓库配置...")
    subprocess.run(['git', 'remote', 'remove', 'origin'], check=False)
# 添加新的远程仓库
print(f"\n➕ 添加远程仓库...")
result = subprocess.run(['git', 'remote', 'add', 'origin', repo_url], 
                       capture_output=True, text=True)
if result.returncode == 0:
    print("✅ 远程仓库添加成功")
else:
    print(f"⚠️ 添加远程仓库结果: {result.stderr}")
# 验证远程仓库
result = subprocess.run(['git', 'remote', '-v'], capture_output=True, text=True)
print("\n📋 远程仓库配置:")
print(result.stdout)
# 推送代码到main分支
print("\n🚀 推送代码到GitHub...")
print("   这可能需要输入GitHub用户名和密码/Token...")
result = subprocess.run(['git', 'push', '-u', 'origin', 'main'], 
                       capture_output=True, text=True)
print(f"返回码: {result.returncode}")
print(f"输出: {result.stdout}")
if result.stderr:
    print(f"错误/提示: {result.stderr}")
if result.returncode == 0:
    print("\n" + "=" * 60)
    print("🎉 推送成功！")
    print("=" * 60)
    print(f"\n🔗 仓库地址: https://github.com/nanxi270-boop/AIis-available.")
    utils.set_state(success=True, pushed=True, repo_url=repo_url)
else:
    print("\n" + "=" * 60)
    print("❌ 推送遇到问题")
    print("=" * 60)
    print("\n💡 可能的解决方案:")
    print("   1. 检查网络连接")
    print("   2. 确认GitHub账号密码或Personal Access Token正确")
    print("   3. 如果是私有仓库，确保有访问权限")
    utils.set_state(success=False, error="推送失败", details=result.stderr)