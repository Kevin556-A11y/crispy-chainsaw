#!/usr/bin/env python3
"""
直接解决方案 - 绕过Streamlit的环境问题
使用Python直接读取Excel数据并提供替代方案
"""
import sys, os, subprocess

print("正在执行直接解决方案...")

# 1. 强制安装openpyxl
print("\n1. 强制安装openpyxl到指定环境...")
try:
    # 使用绝对路径强制安装
    cmd = ["C:\Python3\python.exe", "-m", "pip", "install", "--upgrade", "--force-reinstall", "openpyxl"]
    print(f"执行命令: {' '.join(cmd)}")
    subprocess.run(cmd, check=True)
    print("✅ openpyxl强制安装成功")
except Exception as e:
    print(f"❌ 安装失败: {e}")

# 2. 创建一个简单的Python脚本，不使用Streamlit，直接读取Excel数据
print("\n2. 创建直接读取Excel的测试脚本...")
test_script = '''
import sys, os
print(f"Python解释器路径: {sys.executable}")
print(f"Python版本: {sys.version}")

# 检查openpyxl
openpyxl_available = False
try:
    import openpyxl
    print(f"✅ openpyxl已安装: 版本 {openpyxl.__version__}")
    print(f"openpyxl路径: {openpyxl.__file__}")
    openpyxl_available = True
    
    # 检查Excel文件
    import pandas as pd
    if os.path.exists('两版合并后的年报数据_完整版.xlsx'):
        print("✅ 找到Excel文件")
        
        # 读取数据
        print("正在读取Excel数据...")
        df = pd.read_excel('两版合并后的年报数据_完整版.xlsx', engine='openpyxl', nrows=20)
        print(f"✅ 成功读取 {len(df)} 行数据")
        print("\n数据样例:")
        print(df.head())
        print("\n列名:", list(df.columns))
    else:
        print("❌ 未找到Excel文件")
        
except ImportError as e:
    print(f"❌ openpyxl导入失败: {e}")
    sys.exit(1)
except Exception as e:
    print(f"❌ 其他错误: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
'''

with open('direct_test.py', 'w', encoding='utf-8') as f:
    f.write(test_script)

print("\n3. 运行直接读取测试...")
subprocess.run(["C:\Python3\python.exe", "direct_test.py"])

print("\n4. 最终启动命令...")
print("使用以下命令启动Streamlit应用:")
print("C:\Python3\python.exe -m streamlit run digitization_index_app.py --server.port 8506")

print("\n" + "#"*60)
print("直接解决方案执行完成。")
print("如果直接读取测试成功但Streamlit仍然失败，请检查:")
print("1. 是否有多个Python版本冲突")
print("2. 是否有环境变量PYTHONPATH设置错误")
print("3. 尝试重启计算机后再次运行")
print("#"*60)