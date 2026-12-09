# ETF前复权和分红数据功能实现总结

## 概述
已成功实现ETF数据的前复权下载和分红数据获取功能。

## 主要修改

### 1. 配置文件修改 (`config/indices_config.json`)

添加了全局复权类型配置：

```json
{
  "adjust_type": "qfq",
  "indices": {
    ...
  }
}
```

**复权类型说明：**
- `"qfq"`: 前复权（推荐用于回测和技术分析，价格连续）
- `"hfq"`: 后复权
- `""`: 不复权（原始价格）

### 2. 数据采集器修改 (`src/data_collector.py`)

#### 2.1 新增配置加载
- 修改了 `_load_config()` 为 `_load_full_config()`
- 新增 `self.adjust_type` 属性，从配置文件读取复权类型
- 默认值为 `"qfq"`（前复权）

#### 2.2 ETF数据下载支持前复权
在 `fetch_index_data()` 方法中：
```python
# 获取复权类型配置
adjust = self.adjust_type  # 使用配置的复权类型
self.logger.info(f"Using adjust type: {adjust} for ETF {index_code}")

df = ak.stock_zh_a_hist(
    symbol=akshare_symbol,
    period='daily',
    start_date=start_date_str,
    end_date=end_date_str,
    adjust=adjust  # 使用配置的复权类型
)
```

#### 2.3 新增分红数据下载功能
新增两个方法：

**`fetch_dividend_data(index_code)`**
- 获取ETF的分红数据
- 只对 `data_type="etf"` 的标的有效
- 使用 `ak.fund_etf_dividend_sina()` 函数

**`save_dividend_to_csv(df, index_code)`**
- 保存分红数据到 `data/dividends/` 目录
- 文件命名格式：`{代码}_{名称}_dividend.csv`

#### 2.4 修改 `fetch_and_save()` 方法
- 自动检测ETF类型
- 在下载历史数据后，自动下载并保存分红数据

```python
# 如果是ETF，同时获取并保存分红数据
index_info = self.SUPPORTED_INDICES.get(index_code, {})
if index_info.get('data_type') == 'etf':
    dividend_df = self.fetch_dividend_data(index_code)
    if dividend_df is not None:
        self.save_dividend_to_csv(dividend_df, index_code)
```

## 使用方法

### 方法1：使用默认配置（推荐）
配置文件中已设置 `"adjust_type": "qfq"`，直接运行即可：

```python
from capital_data.src.data_collector import DataCollector

collector = DataCollector(
    data_dir='./data',
    config_path='./config/indices_config.json'
)

# 下载ETF数据（自动使用前复权）
collector.fetch_and_save('159380.SZ')
```

### 方法2：修改配置文件
编辑 `config/indices_config.json`：

```json
{
  "adjust_type": "hfq",  # 改为后复权
  "indices": {
    ...
  }
}
```

### 方法3：批量更新所有数据
```python
# 更新所有指数和ETF（包括分红数据）
collector.update_all_indices()
```

## 数据文件结构

```
data/
├── indices/                    # 指数和ETF历史数据
│   ├── 159380_SZ_A500ETF易方达.csv
│   ├── 159338_SZ_博时中证A500ETF.csv
│   └── ...
├── dividends/                  # ETF分红数据
│   ├── 159380_SZ_A500ETF易方达_dividend.csv
│   ├── 159338_SZ_博时中证A500ETF_dividend.csv
│   └── ...
└── logs/                       # 日志文件
```

## 关键特性

1. **配置化复权类型**：通过配置文件统一管理复权参数
2. **自动分红数据下载**：ETF类型自动下载分红数据
3. **独立存储**：分红数据单独保存在 `dividends/` 目录
4. **向后兼容**：不影响原有指数数据下载功能
5. **日志记录**：完整的日志记录，便于调试

## 测试

运行测试脚本：
```bash
cd capital_data
python test_etf_adjust_dividend.py
```

## 注意事项

1. **前复权的优势**：
   - 价格连续，适合回测
   - 避免分红造成的价格跳空
   - 推荐用于技术分析和量化策略

2. **分红数据**：
   - 新上市的ETF可能没有分红记录
   - 分红数据会保存在独立的CSV文件中
   - 即使没有分红数据，程序也会正常运行

3. **网络问题**：
   - 如遇到连接问题，可重试
   - 程序会记录详细的错误日志

## 相关文件

- 配置文件：`capital_data/config/indices_config.json`
- 数据采集器：`capital_data/src/data_collector.py`
- 测试脚本：`capital_data/test_etf_adjust_dividend.py`
- 数据目录：`capital_data/data/indices/` 和 `capital_data/data/dividends/`