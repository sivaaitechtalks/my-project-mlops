from src.data_build.data_load import data_load
from src.data_build.data_tranformation import data_tranformation
from src.data_build.data_injestion import dataInjest

if __name__=="__main__":
    data_source = "data/raw/data.csv"
    data_injest = dataInjest(data_source)
    data_tran = data_tranformation(data_source)
    data_load = data_load(data_source)
    data_load.data_load()
    print("Data loaded successfully")