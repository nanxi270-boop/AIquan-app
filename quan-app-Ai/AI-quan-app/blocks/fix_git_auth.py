import subprocess
import os
print("=" * 60)
print("🔧 修复Git认证问题")
print("=" * 60)
# 方法1: 使用git credential-manager清除缓存
print("\n🗑️ 方法1: 清除Git凭证缓存...")
result = subprocess.run(['git', 'credential-manager', 'reject'], 
                       input='protocol=https\nhost=github.com\n\n',
                       capture_output=True, text=True)
print(f"结果: {result.returncode}")
# 方法2: 配置Git使用存储模式为store（会提示输入密码）
print("\n🔐 方法2: 配置Git凭证存储...")
subprocess.run(['git', 'config', '--global', 'credential.helper', 'store'], check=False)
print("✅ 已设置为store模式（首次推送时会提示输入用户名密码）")
# 方法3: 尝试使用SSH方式（如果配置了SSH密钥）
print("\n🔑 方法3: 检查SSH配置...")
result = subprocess.run(['ssh', '-T', 'git@github.com'], capture_output=True, text=True)
print(f"SSH测试结果: {result.stderr}")
# 显示当前Git配置
print("\n📋 当前Git配置:")
result = subprocess.run(['git', 'config', '--list'], capture_output=True, text=True)
for line in result.stdout.strip().split('\n'):
    if any(x in line for x in ['user', 'credential', 'remote']):
        print(f"   {line}")
print("\n" + "=" * 60)
print("💡 解决方案建议")
print("=" * 60)
print("""
方案A - 使用Personal Access Token（推荐）:
1. 访问 https://github.com/settings/tokens
2. 点击 "Generate new token (classic)"
3. 勾选 'repo' 权限
4. 生成Token并复制
5. 推送时:
   - 用户名: nanxi270-boop
   - 密码: 粘贴刚才生成的Token
方案B - 在GitHub网站上传文件:
1. 直接访问仓库页面
2. 点击 "Add file" -> "Upload files"
3. 拖拽本地文件上传
""")
utils.set_state(success=True, status="等待用户选择认证方案")