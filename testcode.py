import akshare as ak; 
print('Searching for A500 ETF...'); 
df = ak.fund_name_em(); 
result = df[df['基金简称'].str.contains('A500|a500', case=False, na=False)]; 
print(result[['基金代码', '基金简称']].to_string(index=False))