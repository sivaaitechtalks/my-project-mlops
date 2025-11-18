import pandas as pd

class dataInjest:
    def __init__(self, data_source):
        self.data_source = data_source
        
    def ingest(self, data_source):
        return pd.read_csv(self.data_source)
    

# if __name__ == "__main__":
#     data_source = "data/raw/data.csv"
#     data_ingestor = dataInjest(data_source)
#     data = data_ingestor.ingest()
#     print(data.head())
