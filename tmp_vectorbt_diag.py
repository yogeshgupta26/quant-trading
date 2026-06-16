import vectorbt as vbt
import yfinance as yf
symbol = 'RELIANCE.NS'

# df = yf.download(symbol, period='1mo', auto_adjust=True, progress=False)
df = yf.download(symbol)
 
close = df['Close']
print('df columns', df.columns)
print('close type', type(close), close.name, close.shape)
ema20 = vbt.MA.run(close, 20).ma
ema50 = vbt.MA.run(close, 50).ma
print('ema20 type', type(ema20), getattr(ema20, 'shape', None), getattr(ema20, 'columns', None), getattr(ema20, 'index', None)[:5] if getattr(ema20, 'index', None) is not None else None)
print('ema50 type', type(ema50), getattr(ema50, 'shape', None), getattr(ema50, 'columns', None), getattr(ema50, 'index', None)[:5] if getattr(ema50, 'index', None) is not None else None)
print('ema20 columns', ema20.columns)
print('ema50 columns', ema50.columns)
print('ema20 index equals ema50 index:', ema20.index.equals(ema50.index))
print('ema20 columns equals ema50 columns:', ema20.columns.equals(ema50.columns))
print('ema20 head:\n', ema20.head())
print('ema50 head:\n', ema50.head())
try:
    comp = ema20 > ema50
    print('compare OK type', type(comp), getattr(comp, 'shape', None))
    print(comp.head())
except Exception as e:
    print('compare error', type(e), e)
