import os
# 检查当前工作目录
current_dir = os.getcwd()
print(f"当前工作目录: {current_dir}\n")
# 列出所有文件和文件夹
print("当前目录内容:")
for item in os.listdir(current_dir):
    item_path = os.path.join(current_dir, item)
    if os.path.isdir(item_path):
        print(f"📁 {item}/")
    else:
        print(f"📄 {item}")
utils.set_state(success=True, directory=current_dir)