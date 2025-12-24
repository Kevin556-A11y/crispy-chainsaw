#!/usr/bin/env python3
# 简单的openpyxl功能测试脚本

import sys, os

def main():
    print("=== 简单openpyxl测试 ===")
    print(f"Python解释器: {sys.executable}")
    print(f"Python版本: {sys.version}")
    
    # 1. 测试openpyxl导入
    print("\n1. 测试openpyxl导入:")
    try:
        import openpyxl
        print(f"✓ openpyxl已安装，版本: {openpyxl.__version__}")
        print(f"   安装路径: {openpyxl.__file__}")
    except ImportError as e:
        print(f"✗ openpyxl导入失败: {e}")
        return 1
    
    # 2. 测试pandas导入
    print("\n2. 测试pandas导入:")
    try:
        import pandas as pd
        print(f"✓ pandas已安装，版本: {pd.__version__}")
    except ImportError as e:
        print(f"✗ pandas导入失败: {e}")
        return 1
    
    # 3. 测试Excel文件读取
    print("\n3. 测试Excel文件读取:")
    excel_file = '两版合并后的年报数据_完整版.xlsx'
    if os.path.exists(excel_file):
        print(f"✓ 找到Excel文件: {excel_file}")
        try:
            df = pd.read_excel(excel_file, engine='openpyxl', nrows=10)
            print(f"✓ 成功读取 {len(df)} 行数据")
            print(f"   列名: {list(df.columns)}")
            print("\n数据样例:")
            print(df.head())
        except Exception as e:
            print(f"✗ Excel读取失败: {e}")
            import traceback
            traceback.print_exc()
            return 1
    else:
        print(f"✗ 未找到Excel文件: {excel_file}")
        return 1
    
    print("\n=== 测试完成，所有功能正常! ===")
    return 0

if __name__ == "__main__":
    sys.exit(main())