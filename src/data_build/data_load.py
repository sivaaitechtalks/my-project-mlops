from src.data_build.data_tranformation import data_tranformation
import pandas as pd
import os

class data_load(data_tranformation):
    def data_load(self):
        output_dir = "data/processed"
        file_name = "data_processed.csv"
        og_path = os.path.join(output_dir, file_name)
        if not os.path.exists(og_path):
            os.makedirs(output_dir, exist_ok=True)
        self.data_trans().to_csv(og_path, index=False)
        return self.data_trans()

# if __name__=="__main__":
#     dl = data_load("data/raw/data.csv")
#     tr_df = dl.data_load()
#     print(tr_df)