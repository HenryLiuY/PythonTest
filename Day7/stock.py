# import yfinance as yf
# import datetime as dt
# # import pandas as pd
# # import matplotlib.pyplot as plt
#
# symbol = "002594.SZ"
# # start_date = "2025-05-01"
# # end_date = "2025-06-01"
#
# end_date = dt.datetime.now()
# start_date = end_date - dt.timedelta(days=5)
#
# data = yf.download(tickers=symbol, start=start_date, end=end_date)
# print(data.describe())

#=================================================================================================

# import yfinance as yf
# import pandas as pd
# import datetime as dt
#
# from yfinance.utils import auto_adjust
#
#
# def download_stock_data(ticker, start_date, end_date):
#     # 下载指定股票的历史数据
#     stockdata = yf.download(tickers=ticker, start=start_date, end=end_date, auto_adjust=False)
#
#     # 选择我们感兴趣的列
#     data = stockdata[['Open', 'High', 'Low', 'Close']]
#
#     return data
#
#
# def save_to_csv(data, filename):
#     # 将数据保存到CSV文件
#     data.to_csv(filename)
#
#
# # 定义开始日期和结束日期
# end_date = dt.datetime.now()
# start_date = end_date - dt.timedelta(days=5)  # 回溯五年
#
# # 比亚迪A股的股票代码
# ticker = "002594.SZ"
#
# # 下载数据
# stock_data = download_stock_data(ticker, start_date, end_date)
#
# # 保存数据到CSV文件
# save_to_csv(stock_data, "byd_stock_data.csv")

import tushare as ts
import matplotlib.pyplot as plt
import pandas as pd

"""
官网：https://tushare.pro/register?reg=429758
注册
个人主页
接口TOKEN
"""
symbol = "300274.SZ"
startdate = "20250601"
enddate = "20250820"

ts.set_token("8ea88450a23eb5c67941d16bcd18c80d82517b83f7aa2434810121d7")
pro = ts.pro_api()
df = pro.daily(ts_code=symbol, start_date=startdate, end_date=enddate)

print((df))
df['close'].plot(figsize=(15, 10), label=symbol)
plt.title(f"{symbol} Stock Price")
plt.xlabel("Date")
plt.ylabel("Price")
plt.legend()
plt.show()
