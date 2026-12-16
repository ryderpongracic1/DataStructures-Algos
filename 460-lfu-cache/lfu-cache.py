from collections import defaultdict, OrderedDict
class LFUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity

        self.key_freq = {} # key -> frequency

        # {freq_0 -> Dict({lru_key -> value}, ..., {mru_key -> value}), freq_x-> ... }
        self.buckets = defaultdict(OrderedDict)

        self.min_freq = 0

    # Increment key's usage frequency & reset to MRU
    def _touch(self, key):
        freq = self.key_freq[key]
        val = self.buckets[freq].pop(key) # pops key's value

        if not self.buckets[freq]:
            del self.buckets[freq]
            if self.min_freq == freq:
                self.min_freq += 1

        # increment key's frequency
        freq += 1
        self.key_freq[key] = freq # overwrite key's old freq

        # refresh kv to frequency's MRU position
        self.buckets[freq][key] = val

        return val


    def get(self, key: int) -> int:
        if key not in self.key_freq:
            return -1

        # increment usage, refresh to MRU, & return value
        return self._touch(key)

    def put(self, key: int, value: int) -> None:
        # no LFU eviction needed
        if key in self.key_freq:
            self._touch(key)
            freq = self.key_freq[key] # get the just-incremented freq
            self.buckets[freq][key] = value # overwrite new value
            return
        
        # LFU-LRU eviction needed
        if len(self.key_freq) == self.capacity:
            lru_key, _ = self.buckets[self.min_freq].popitem(last=False) # k,v
            del self.key_freq[lru_key]

            if not self.buckets[self.min_freq]:
                del self.buckets[self.min_freq]

        self.key_freq[key] = 1 # new key -> used 1 time
        self.buckets[1][key] = value # freq 1 -> key:value
        self.min_freq = 1


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)