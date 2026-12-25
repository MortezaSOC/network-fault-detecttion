from fault_detector import FaultDetector
import pandas as pd 
import json
from collections import defaultdict
class ReportGenerator:
    def __init__(self,data,output_data):
        self.data=FaultDetector(data)
        self.output_data=output_data
    def generate_summary(self):
        return {
            "total_device":len(self.data.data_f.df),
            "fault_summary":self.data.get_fault_summary()}
    def export_json(self):
        if not self.output_data.endswith(".json"):
            raise ValueError("data type must be a json file")
        gs=self.generate_summary()
        try:
            with open(self.output_data,"w") as f:
                json.dump(gs,f,indent=4)
        except FileNotFoundError:
            print("file not found in this path")
            return self.output_data
        except PermissionError:
            print("permission denied access ")
            return self.output_data
        return "data successfully save to json file"
    def export_csv(self):
        if not self.output_data.endswith(".csv"):
            raise ValueError("data type must be a csv file")
        gs=self.data.get_fault_summary()
        result=defaultdict(list)
        for k,v in gs.items():
            for j,i in v.items():
                    for a,b in i.items():
                        result[k].append(j)
                        result[k].append(a)
                        result[k].append(b)
        try:
            data=pd.DataFrame(result)
            df=data.to_csv(self.output_data,index=False)
        except FileNotFoundError:
            print("file not found in this path")
            return pd.DataFrame()
        except PermissionError:
            print("permission denied access")
            return pd.DataFrame()
        return "data successfully save to csv file"


        