from src.data_build.data_injestion import dataInjest

class data_tranformation(dataInjest):
    def data_trans(self):
        data = self.ingest(self.data_source)
        data[['A', 'B']] = data[['A', 'B']].astype(int)
        data['C'] = data['A'] + data['B']
        return data

# if __name__=="__main__":
#     dt = data_tranformation("data/raw/data.csv")
#     tr_df = dt.data_trans()
#     print(tr_df)