#!/usr/bin/env python3
"""
专门用于检查Streamlit实际使用的Python环境的脚本
"""
import sys, os, subprocess

def print_section(title):
    print(f"\n{'='*50}")
    print(f"{title}")
    print(f"{'='*50}")

print_section("Streamlit环境深度检查")

# 1. 检查Streamlit安装位置
print_section("1. Streamlit安装信息")
try:
    import streamlit
    print(f"✅ Streamlit已安装: 版本 {streamlit.__version__}")
    print(f"Streamlit路径: {streamlit.__file__}")
    print(f"Streamlit所在Python环境: {os.path.dirname(os.path.dirname(streamlit.__file__))}")
except ImportError:
    print(f"❌ Streamlit未安装")

# 2. 创建一个临时的Streamlit脚本来检测其运行环境
temp_st_script = '''
import sys, os
import streamlit as st
import pandas as pd

st.write("### Streamlit运行环境检测")
st.write(f"Python解释器路径: {sys.executable}")
st.write(f"Python版本: {sys.version}")
st.write(f"sys.path: {sys.path}")

# 检查openpyxl
openpyxl_available = False
try:
    import openpyxl
    st.success(f"✅ openpyxl已安装: 版本 {openpyxl.__version__}")
    st.write(f"openpyxl路径: {openpyxl.__file__}")
    openpyxl_available = True
    
    # 尝试读取Excel文件
    if os.path.exists('两版合并后的年报数据_完整版.xlsx'):
        try:
            df = pd.read_excel('两版合并后的年报数据_完整版.xlsx', engine='openpyxl', nrows=5)
            st.success("✅ Excel文件读取成功")
        except Exception as e:
            st.error(f"❌ Excel文件读取失败: {e}")
    else:
        st.warning("⚠️ Excel文件不存在")
        
except ImportError as e:
    st.error(f"❌ openpyxl未安装或无法导入: {e}")
    
    # 检查pip列表
    import subprocess
    try:
        pip_list = subprocess.check_output([sys.executable, '-m', 'pip', 'list'], universal_newlines=True)
        if 'openpyxl' in pip_list:
            st.warning("⚠️ openpyxl在pip列表中但无法导入")
        else:
            st.warning("⚠️ openpyxl不在pip列表中")
    except Exception as pip_e:
        st.error(f"检查pip列表出错: {pip_e}")
'''  

with open('temp_st_env.py', 'w', encoding='utf-8') as f:
    f.write(temp_st_script)

print_section("2. 运行Streamlit环境检测脚本")
print("正在启动Streamlit临时应用来检测实际运行环境...")
print("请在浏览器中查看结果，然后按Ctrl+C停止脚本")
print("\n启动命令:")
print(f"{sys.executable} -m streamlit run temp_st_env.py --server.port 8505")
print("\n访问地址: http://localhost:8505")
print("\n按Ctrl+C停止脚本")

# 运行Streamlit临时应用
subprocess.run([sys.executable, '-m', 'streamlit', 'run', 'temp_st_env.py', '--server.port', '8505'])

# 清理临时文件
try:
    os.remove('temp_st_env.py')
except:
    pass

print_section("3. 最终解决方案建议")
print("\n基于以上检测结果，可能的解决方案：")
print("\n1. 使用与Streamlit相同的Python环境安装openpyxl:")
print(f"   {sys.executable} -m pip install --upgrade --force-reinstall openpyxl")
print("\n2. 或使用绝对路径确保环境一致:")
print(f"   C:\Python3\python.exe -m pip install --upgrade --force-reinstall openpyxl")
print("   C:\Python3\python.exe -m streamlit run digitization_index_app.py --server.port 8506")
print("\n3. 检查是否有多个Python版本或虚拟环境干扰")