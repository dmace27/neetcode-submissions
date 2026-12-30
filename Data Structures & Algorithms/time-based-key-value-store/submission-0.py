class TimeMap:

    def __init__(self):
        self.time_map = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.time_map:
            self.time_map[key] = {}
        
        self.time_map[key][timestamp] = value

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.time_map:
            return ""
        if key in self.time_map:
            while timestamp >= 0:
                if timestamp in self.time_map[key]:
                    return self.time_map[key][timestamp]
                else:
                    timestamp -= 1
            
            return ""

