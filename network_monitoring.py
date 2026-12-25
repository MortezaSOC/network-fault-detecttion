import pandas as pd
class NetworkMonitoring:
    def __init__(self,data_m):
        self.data_m=data_m
        if not isinstance(self.data_m,str):
            raise TypeError("file path should be a str")
        if not self.data_m.endswith(".csv"):
            raise ValueError("data type must be a csv file")
    def __repr__(self):
        return f"NetworkMonitoring with data_m:{self.data_m}"
    def load_data(self):
        try:
            data=pd.read_csv(self.data_m,usecols=["timestamp","device","destination_ip",
                            "status","latency_ms","packet_loss_percent","dns_status"])
        except FileNotFoundError:
            print("file not found in this path")
            return pd.DataFrame()
        except PermissionError:
            print("permission denied access")
            return pd.DataFrame()
        return data.loc[:,~data.columns.str.contains("^Unnamed")]
    def get_device_data(self,name_d:str):
        if not isinstance(name_d,str):
            raise TypeError("device name should be a str")
        return self.load_data()[self.load_data()["device"]==name_d]
    def get_columns_data(self):
        return self.load_data().columns.to_list()
        
       
        
        
