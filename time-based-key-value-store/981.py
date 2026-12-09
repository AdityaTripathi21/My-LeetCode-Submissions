"""Design a time-based key-value data structure that can store multiple values for the same key at different time stamps and retrieve the key's value at a certain timestamp.

Implement the TimeMap class:

TimeMap() Initializes the object of the data structure.
void set(String key, String value, int timestamp) Stores the key key with the value value at the given time timestamp.
String get(String key, int timestamp) Returns a value such that set was called previously, with timestamp_prev <= timestamp. If there are multiple such values, it returns the value associated with the largest timestamp_prev. If there are no values, it returns "".

1 <= key.length, value.length <= 100
key and value consist of lowercase English letters and digits.
1 <= timestamp <= 10^7
All the timestamps timestamp of set are strictly increasing. -> MOST IMPORTANT CONSTRAINT
At most 2 * 10^5 calls will be made to set and get.


obviously need a map with a string as a key and then for the value we need an int, however there's also a timestamp associated with every value. Also, the same key can store multiple values, so need some kind of array data structure for the values. Also, the values need to be ordered, because when we call a get with a timestamp, it needs to return the value at that timestamp, or the value with the greatest timestamp before. If there aren't any values, return "". Even with an array, the get method with take O(n) time because you'll have to search a list for the key. 

For each key, we can store the timestamp associated with the value as well, so it would be a 2-tuple of (value, timestamp), since we know that all timestamps of set are stricty increasing, every value for every key is sorted in ascending order, so like for a key x, its values could be [("b", 1), ("c", 4), ("bro", 5)], we can use binary search to find the value for set, so calls made to set will be O(lg n) instead of O(n)."""

class TimeMap:

    def __init__(self):
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.store:
            self.store[key].append((value, timestamp))
        else:
            self.store[key] = [(value, timestamp)]

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""
        best = ""
        l = 0
        r = len(self.store[key]) - 1
        while l <= r:
            m = (l + r) // 2
            if self.store[key][m][1] == timestamp:
                return self.store[key][m][0]
            elif self.store[key][m][1] < timestamp:
                best = self.store[key][m][0]
                l = m + 1
            else:
                r = m -1
        return best
        

        


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)