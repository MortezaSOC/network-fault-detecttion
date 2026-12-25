from network_monitoring import NetworkMonitoring as nm
class ConnectivityAnalyzer:
    def __init__(self,data_a):
        self.data_a=nm(data_a)
        self.df=self.data_a.load_data()
    def analyze_connectivity_status(self):
        dt=self.df.groupby("device")["status"].value_counts()
        return dt.unstack(fill_value=0).to_dict(orient="index")
    def analyze_latency(self):
        data=self.df.groupby("device")["latency_ms"].agg(["max","min","mean"])
        return data.to_dict(orient="index")
    def analyze_dns_status(self):
        dt=self.df.groupby("device")["dns_status"].value_counts()
        return dt.unstack(fill_value=0).to_dict(orient="index")
    def analyze_packet_loss(self):
        dt=self.df.groupby("device")["packet_loss_percent"]
        return dt.agg(["min","max","mean"]).to_dict(orient="index") 
    

    

