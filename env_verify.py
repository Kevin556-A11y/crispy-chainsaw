#!/usr/bin/env python3
"""
Python环境验证脚本 - 专门用于解决openpyxl依赖问题
"""
import sys, os, subprocess

def print_section(title):
    print(f"\n{'='*50}")
    print(f"{title}")
    print(f"{'='*50}")

# 1. 基本环境信息
print_section("1. 基本环境信息")
print(f"Python解释器路径: {sys.executable}")
print(f"Python版本: {sys.version}")
print(f"当前工作目录: {os.getcwd()}")
print(f"sys.path: {sys.path}")

# 2. openpyxl状态检查
print_section("2. openpyxl状态检查")
openpyxl_available = False
try:
    import openpyxl
    print(f"✅ openpyxl已安装: 版本 {openpyxl.__version__}")
    print(f"openpyxl路径: {openpyxl.__file__}")
    openpyxl_available = True
except ImportError as e:
    print(f"❌ openpyxl未安装或无法导入: {e}")

# 3. pip列表检查
print_section("3. pip列表检查")
try:
    pip_list = subprocess.check_output([sys.executable, '-m', 'pip', 'list'], universal_newlines=True)
    if 'openpyxl' in pip_list:
        print(f"⚠️ openpyxl在pip列表中但无法导入")
        print("这表明存在环境路径问题")
    else:
        print(f"⚠️ openpyxl不在pip列表中")
        print("这表明openpyxl确实需要安装")
    
    # 查找openpyxl相关条目
    print("\n--- openpyxl相关pip条目 ---")
    for line in pip_list.split('\n'):
        if 'openpyxl' in line:
            print(line.strip())
except Exception as pip_e:
    print(f"检查pip列表出错: {pip_e}")

# 4. site-packages路径检查
print_section("4. site-packages路径检查")
try:
    import site
    print(f"sys.path中的site-packages路径:")
    for path in sys.path:
        if 'site-packages' in path:
            print(f"  - {path}")
    
    print(f"\nsite.getsitepackages(): {site.getsitepackages()}")
    print(f"site.getusersitepackages(): {site.getusersitepackages()}")
    
    # 检查openpyxl目录是否存在
    for sp_path in site.getsitepackages():
        openpyxl_path = os.path.join(sp_path, 'openpyxl')
        if os.path.exists(openpyxl_path):
            print(f"\n✅ 找到openpyxl目录: {openpyxl_path}")
            print(f"   目录内容: {os.listdir(openpyxl_path)[:5]}...")
        else:
            print(f"❌ 未找到openpyxl目录: {openpyxl_path}")
except Exception as e:
    print(f"检查site-packages出错: {e}")

# 5. 尝试强制重新安装
print_section("5. 尝试强制重新安装openpyxl")
if not openpyxl_available:
    choice = input("\n是否尝试强制重新安装openpyxl? (y/n): ")
    if choice.lower() == 'y':
        try:
            print("正在执行安装命令...")
            cmd = [sys.executable, '-m', 'pip', 'install', '--upgrade', '--force-reinstall', 'openpyxl']
            print(f"执行命令: {' '.join(cmd)}")
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                print("✅ 安装成功!")
                print("安装输出:", result.stdout)
                
                # 重新检查
                print("\n--- 重新检查openpyxl ---")
                try:
                    import openpyxl
                    print(f"✅ openpyxl现在可用: 版本 {openpyxl.__version__}")
                except ImportError:
                    print("❌ 安装后仍无法导入，请检查环境变量")
            else:
                print("❌ 安装失败!")
                print("错误输出:", result.stderr)
                print("请手动执行以下命令:")
                print(f"{sys.executable} -m pip install --upgrade --force-reinstall openpyxl")
                
        except Exception as e:
            print(f"安装过程出错: {e}")

# 6. 应用启动命令建议
print_section("6. 应用启动命令建议")
print("\n推荐使用以下命令启动应用:")
print(f"{sys.executable} -m streamlit run digitization_index_app.py --server.port 8504")

print("\n" + "#"*60)
print("完成环境验证。根据验证结果选择合适的解决方案。")
print("#"*60)