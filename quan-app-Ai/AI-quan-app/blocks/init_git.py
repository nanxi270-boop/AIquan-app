import subprocess
import os
# 切换到项目目录
project_dir = os.getcwd()
os.chdir(project_dir)
print(f"当前工作目录: {project_dir}\n")
# 初始化Git仓库
print("🔄 正在初始化Git仓库...")
result = subprocess.run(['git', 'init'], capture_output=True, text=True)
if result.returncode == 0:
    print("✅ Git仓库初始化成功！\n")
    # 添加所有文件到暂存区
    print("📦 正在添加文件到暂存区...")
    result = subprocess.run(['git', 'add', '.'], capture_output=True, text=True)
    if result.returncode == 0:
        print("✅ 文件已添加到暂存区\n")
        # 创建初始提交
        print("💾 正在创建初始提交...")
        result = subprocess.run(['git', 'commit', '-m', 'Initial commit: AI智能增强版交易界面'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ 初始提交创建成功！\n")
            # 查看Git状态
            print("📊 当前Git状态:")
            result = subprocess.run(['git', 'status'], capture_output=True, text=True)
            print(result.stdout)
            utils.set_state(success=True, message="Git仓库初始化完成")
        else:
            print(f"❌ 提交失败: {result.stderr}")
            utils.set_state(success=False, error=result.stderr)
    else:
        print(f"❌ 添加文件失败: {result.stderr}")
        utils.set_state(success=False, error=result.stderr)
else:
    print(f"❌ Git初始化失败: {result.stderr}")
    utils.set_state(success=False, error=result.stderr)