from connectivity_analyzer import ConnectivityAnalyzer as ca
class FaultDetector:
    def __init__(self,data_f):
        self.data_f=ca(data_f)
    def detect_unreachable_deivce(self):
        return {device:{"unreachable":item.get("unreachable",None)}
        for device,item in self.data_f.analyze_connectivity_status().items()
        if item["unreachable"] > 5}
    def detect_high_latency(self):
        result={}
        for device,latency in self.data_f.analyze_latency().items():
            if latency["max"] > 100:
                result.setdefault(device,{"max":latency.get("max",None)})
        return result
    def detect_packet_loss(self):
        return {devices:{"average":value} 
        for average,device in self.data_f.analyze_packet_loss().items()
        for devices,value in device.items()
        if average=="max" and value > 2 }
    def detect_dns_failures(self):
        return {device:{"failed":item.get("failed",None)} 
        for device,item in self.data_f.analyze_dns_status().items()if item["failed"] > 10 }
    def get_fault_summary(self):
        return {
            "unreachable_device":self.detect_unreachable_deivce(),
            "high_latency":self.detect_high_latency(),
            "packet_loss":self.detect_packet_loss(),
            "dns_failures":self.detect_dns_failures()}
