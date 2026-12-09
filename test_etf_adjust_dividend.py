"""
测试ETF前复权数据和分红数据下载
"""
import sys
import os
from pathlib import Path

# 设置UTF-8编码（Windows环境）
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# 添加父目录到路径
sys.path.insert(0, str(Path(__file__).parent))

from src.data_collector import DataCollector

def main():
    print("=" * 60)
    print("测试ETF前复权数据和分红数据下载")
    print("=" * 60)
    
    # 创建数据采集器
    collector = DataCollector(
        data_dir='./data',
        config_path='./config/indices_config.json'
    )
    
    # 显示当前配置的复权类型
    print(f"\n当前配置的复权类型: {collector.adjust_type}")
    print(f"- qfq: 前复权（推荐用于回测）")
    print(f"- hfq: 后复权")
    print(f"- '': 不复权\n")
    
    # 测试ETF代码
    test_etf_codes = ['159380.SZ', '159338.SZ']
    
    for etf_code in test_etf_codes:
        if etf_code not in collector.SUPPORTED_INDICES:
            print(f"警告: {etf_code} 不在配置文件中")
            continue
        
        etf_info = collector.SUPPORTED_INDICES[etf_code]
        print(f"\n{'=' * 60}")
        print(f"处理 ETF: {etf_info['name']} ({etf_code})")
        print(f"{'=' * 60}")
        
        # 1. 下载ETF历史数据（前复权）
        print(f"\n1. 下载 {etf_info['name']} 历史数据（使用{collector.adjust_type}复权）...")
        success = collector.fetch_and_save(etf_code)
        
        if success:
            print(f"[OK] ETF历史数据下载成功")
            
            # 读取并显示前几行数据
            import pandas as pd
            filename = f"{etf_code.replace('.', '_')}_{etf_info['name']}.csv"
            filepath = collector.indices_dir / filename
            df = pd.read_csv(filepath)
            print(f"\n数据预览 (前5行):")
            print(df.head())
            print(f"\n总共 {len(df)} 条记录")
        else:
            print(f"[FAIL] ETF历史数据下载失败")
        
        # 2. 下载ETF分红数据
        print(f"\n2. 下载 {etf_info['name']} 分红数据...")
        dividend_df = collector.fetch_dividend_data(etf_code)
        
        if dividend_df is not None and not dividend_df.empty:
            save_success = collector.save_dividend_to_csv(dividend_df, etf_code)
            if save_success:
                print(f"[OK] 分红数据下载成功")
                print(f"\n分红数据预览:")
                print(dividend_df.head())
                print(f"\n总共 {len(dividend_df)} 条分红记录")
            else:
                print(f"[FAIL] 分红数据保存失败")
        else:
            print(f"[INFO] 暂无分红数据或下载失败")
    
    # 检查数据可用性
    print(f"\n{'=' * 60}")
    print("数据可用性检查:")
    print(f"{'=' * 60}")
    availability = collector.check_data_availability()
    print(availability)
    
    # 列出分红数据文件
    print(f"\n{'=' * 60}")
    print("分红数据文件:")
    print(f"{'=' * 60}")
    dividend_files = list(collector.dividends_dir.glob('*.csv'))
    if dividend_files:
        for f in dividend_files:
            print(f"  - {f.name}")
    else:
        print("  (暂无分红数据文件)")

if __name__ == '__main__':
    main()