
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
        print("
数据样例:")
        print(df.head())
        print("
列名:", list(df.columns))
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
