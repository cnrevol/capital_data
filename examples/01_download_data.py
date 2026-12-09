"""
示例1: 下载指数数据

演示如何使用DataCollector下载中国A股指数的历史数据
"""

import sys
from pathlib import Path

# 添加父目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.data_collector import DataCollector


def main():
    """主函数"""
    print("="*60)
    print("示例1: 下载指数数据")
    print("="*60 + "\n")
    
    # 创建数据采集器
    collector = DataCollector(
        data_dir='./data',
        config_path='./config/indices_config.json'
    )
    
    # 显示支持的指数列表
    print("1. 查看支持的指数:")
    print("-"*60)
    indices_df = collector.get_supported_indices()
    print(indices_df.to_string(index=False))
    print("\n")
    
    # 检查本地数据可用性
    print("2. 检查本地数据可用性:")
    print("-"*60)
    availability_df = collector.check_data_availability()
    print(availability_df.to_string(index=False))
    print("\n")
    
    # 示例：下载第一个配置的标的
    print("3. 下载单个标的数据（配置中的第一个）:")
    print("-"*60)
    if len(collector.SUPPORTED_INDICES) > 0:
        first_code = list(collector.SUPPORTED_INDICES.keys())[0]
        first_info = collector.SUPPORTED_INDICES[first_code]
        print(f"下载: {first_info['name']} ({first_code})")
        
        success = collector.fetch_and_save(
            index_code=first_code,
            start_date=first_info['launch_date']
        )
        
        if success:
            print("[OK] 下载成功！")
        else:
            print("[FAIL] 下载失败（可能是网络问题）")
    else:
        print("配置文件中没有定义任何标的")
    print("\n")
    
    # 批量下载所有配置的标的
    print("4. 批量下载所有配置的标的:")
    print("-"*60)
    print(f"将下载配置文件中定义的 {len(collector.SUPPORTED_INDICES)} 个标的")
    print("提示: 如需跳过批量下载，请注释掉下面的代码行")
    print("")
    
    collector.update_all_indices()
    
    print("\n")
    
    # 按需下载示例
    print("5. 按需下载特定标的:")
    print("-"*60)
    print("示例：从配置中选择部分标的下载")
    
    # 获取配置中的前两个标的作为示例
    target_indices = list(collector.SUPPORTED_INDICES.keys())[:2]
    
    if len(target_indices) > 0:
        print(f"将下载: {', '.join(target_indices)}")
        for index_code in target_indices:
            info = collector.SUPPORTED_INDICES[index_code]
            print(f"\n下载 {info['name']} ({index_code})...")
            collector.fetch_and_save(
                index_code=index_code,
                start_date=info['launch_date']
            )
    else:
        print("配置文件中没有定义任何标的")
    
    print("\n" + "="*60)
    print("数据下载完成！")
    print("="*60)


if __name__ == '__main__':
    main()