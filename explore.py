#!/usr/bin/env python3
import pandas as pd
class Explorer:
    def __init__(self,data): self.df = pd.read_csv(data) if isinstance(data,str) else data
    def summary(self): return {"rows":len(self.df),"cols":list(self.df.columns)}
if __name__=="__main__":
    import sys; e=Explorer(sys.argv[1]); s=e.summary(); print(f"Rows: {s['rows']}, Cols: {s['cols']}")
