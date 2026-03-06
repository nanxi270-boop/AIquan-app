import os
print("=" * 60)
print("📁 AI智能增强版交易界面 - 项目文件清单")
print("=" * 60)
# 项目根目录
project_dir = r"C:\Users\AYCS\aipywork\CYmciFR8kKizXRwxpvPuq"
print(f"\n📂 项目路径: {project_dir}")
print("\n" + "-" * 60)
print("🎯 核心文件（必须上传）:")
print("-" * 60)
core_files = [
    ("index.html", "主页面"),
    ("task.html", "任务管理页面"),
    ("styles.css", "样式文件"),
    ("script.js", "JavaScript逻辑"),
    ("package.json", "Node.js配置"),
]
for file, desc in core_files:
    filepath = os.path.join(project_dir, file)
    if os.path.exists(filepath):
        size = os.path.getsize(filepath)
        print(f"   ✅ {file:<20} ({size:,} bytes) - {desc}")
    else:
        print(f"   ❌ {file:<20} - 未找到")
print("\n" + "-" * 60)
print("📦 blocks/ 文件夹内容:")
print("-" * 60)
blocks_dir = os.path.join(project_dir, "blocks")
if os.path.exists(blocks_dir):
    for file in sorted(os.listdir(blocks_dir)):
        filepath = os.path.join(blocks_dir, file)
        size = os.path.getsize(filepath)
        print(f"   📄 blocks/{file:<25} ({size:,} bytes)")
else:
    print("   ❌ blocks/ 文件夹不存在")
print("\n" + "-" * 60)
print("💡 GitHub手动上传步骤:")
print("-" * 60)
print("""
1. 访问仓库: https://github.com/nanxi270-boop/AIis-available.
2. 点击绿色按钮 "Add file" → "Upload files"
3. 拖拽或选择以下文件:
   - index.html
   - task.html  
   - styles.css
   - script.js
   - package.json
4. 填写提交信息: "Initial commit: AI智能增强版交易界面"
5. 点击 "Commit changes"
""")
print("\n" + "=" * 60)
print("⚠️ 注意: blocks/ 文件夹中的文件是辅助脚本，不上传也不影响运行")
print("=" * 60)