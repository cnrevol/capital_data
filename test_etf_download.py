"""
测试ETF数据下载功能
"""

import sys
from pathlib import Path

# 添加父目录到路径
sys.path.insert(0, str(Path(__file__).parent))

from src.data_collector import DataCollector


def main():
    """测试ETF数据下载"""
    print("="*60)
    print("测试ETF数据下载功能")
    print("="*60 + "\n")
    
    # 创建数据采集器
    collector = DataCollector(
        data_dir='./data',
        config_path='./capital_data/config/indices_config.json'
    )
    
    # 显示支持的指数和ETF列表
    print("1. 查看支持的指数和ETF:")
    print("-"*60)
    indices_df = collector.get_supported_indices()
    print(indices_df.to_string(index=False))
    print("\n")
    
    # 测试下载ETF数据
    print("2. 测试下载A500 ETF数据 (159380.SZ):")
    print("-"*60)
    try:
        success = collector.fetch_and_save(
            index_code='159380.SZ',
            start_date='2024-09-20',
            end_date='2024-12-31'
        )
        
        if success:
            print("[OK] ETF数据下载成功！")
        else:
            print("[FAIL] ETF数据下载失败！")
    except Exception as e:
        print(f"[ERROR] 下载过程中出错: {str(e)}")
    print("\n")
    
    # 测试下载另一个ETF
    print("3. 测试下载博时A500 ETF数据 (159338.SZ):")
    print("-"*60)
    try:
        success = collector.fetch_and_save(
            index_code='159338.SZ',
            start_date='2024-09-20',
            end_date='2024-12-31'
        )
        
        if success:
            print("[OK] ETF数据下载成功！")
        else:
            print("[FAIL] ETF数据下载失败！")
    except Exception as e:
        print(f"[ERROR] 下载过程中出错: {str(e)}")
    print("\n")
    
    # 检查数据可用性
    print("4. 检查本地数据可用性:")
    print("-"*60)
    availability_df = collector.check_data_availability()
    print(availability_df.to_string(index=False))
    print("\n")
    
    print("="*60)
    print("测试完成！")
    print("="*60)


if __name__ == '__main__':
    main()