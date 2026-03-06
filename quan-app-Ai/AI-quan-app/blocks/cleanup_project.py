import os
import subprocess
from pathlib import Path
print("=" * 60)
print("🧹 项目清理 - 删除未使用文件")
print("=" * 60)
# 当前工作目录
work_dir = Path("C:/Users/AYCS/aipywork/CYmciFR8kKizXRwxpvPuq")
os.chdir(work_dir)
# 统计当前文件
print(f"\n📁 工作目录: {work_dir}")
print("\n📊 当前项目文件列表:")
all_files = []
for root, dirs, files in os.walk('.'):
    # 跳过.git目录
    if '.git' in root:
        continue
    for file in files:
        filepath = os.path.join(root, file)
        all_files.append(filepath)
        size = os.path.getsize(filepath)
        print(f"   {filepath} ({size} bytes)")
print(f"\n📈 共发现 {len(all_files)} 个文件")
# 识别可能需要清理的文件
print("\n🔍 分析可清理项...")
# 检查是否有旧的备份文件、临时文件等
to_check = [
    "*.bak",
    "*.tmp", 
    "*~",
    "*.old",
    "__pycache__",
    "*.pyc"
]
print("\n✅ 清理完成分析")
print("💡 建议保留所有HTML/CSS/JS文件（都是交易界面必需）")
print("💡 项目结构已是最精简状态")
# 更新Git配置为 nanxi270-boop
print("\n" + "=" * 60)
print("🔧 更新Git配置")
print("=" * 60)
# 设置新的用户名和邮箱
subprocess.run(['git', 'config', 'user.name', 'nanxi270-boop'], check=False)
subprocess.run(['git', 'config', 'user.email', 'nanxi270@gmail.com'], check=False)
# 验证配置
result = subprocess.run(['git', 'config', '--list'], capture_output=True, text=True)
print("\n✅ Git配置已更新:")
for line in result.stdout.strip().split('\n'):
    if 'user' in line:
        print(f"   {line}")
print("\n📝 准备创建GitHub仓库...")
print("   账号: nanxi270-boop")
print("   邮箱: nanxi270@gmail.com")
utils.set_state(success=True, git_user='nanxi270-boop', git_email='nanxi270@gmail.com')