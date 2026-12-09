
1. 添加日志处理的功能模块，不要用print。注意日志里不要存在emoji，特殊符号。
2. 在下载数据中添加，中证红利，中证500，中证1000，科创50。 
3. 下载数据通过配置文件，或者参数文件指定，不要写到代码里。




#### ETF 下载 结合 分红数据。

修改，并添加处理

1. 对下载的ETF，使用 前复权 数据，

复权的参数，通过 配置文件配置。

用这个代码例子
---
def stock_zh_a_hist(
    symbol: str = "000001",
    period: str = "daily",
    start_date: str = "19700101",
    end_date: str = "20500101",
    adjust: str = "",
    timeout: float = None,
) -> pd.DataFrame:
    """
    东方财富网-行情首页-沪深京 A 股-每日行情
    https://quote.eastmoney.com/concept/sh603777.html?from=classic
    :param symbol: 股票代码
    :type symbol: str
    :param period: choice of {'daily', 'weekly', 'monthly'}
    :type period: str
    :param start_date: 开始日期
    :type start_date: str
    :param end_date: 结束日期
    :type end_date: str
    :param adjust: choice of {"qfq": "前复权", "hfq": "后复权", "": "不复权"}
    :type adjust: str
    :param timeout: choice of None or a positive float number
    :type timeout: float
    :return: 每日行情
    :rtype: pandas.DataFrame
    """

展示的 stock_zh_a_hist函数中有一个 adjust参数，它用于控制数据是否进行复权处理：
adjust="qfq"：前复权。数据已根据历史分红和送转股进行了调整，价格连续，适合回测和画图。（推荐使用）
---

2. 同时下载 ETF 的分红数据，保存为单独的数据文件。
用这个代码例子
---
import akshare as ak

# 获取基金分红数据
# 参数：基金代码（不带后缀），指标（"分红" 或 "拆分"）
dividend_data = ak.fund_dividend_em(symbol="022456", indicator="分红")
print(dividend_data)
---