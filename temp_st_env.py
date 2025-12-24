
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
