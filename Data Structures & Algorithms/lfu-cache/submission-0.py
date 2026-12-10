from collections import OrderedDict


class LFUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.min_freq = 0
        # key -> [value, freq]
        self.key_map: dict[int, list[int]] = {}
        # freq -> OrderedDict of keys (most recently used at the end)
        self.freq_map: dict[int, OrderedDict[int, None]] = {}

    def _touch(self, key: int) -> None:
        val, freq = self.key_map[key]
        bucket = self.freq_map[freq]
        del bucket[key]

        if not bucket:
            del self.freq_map[freq]
            if self.min_freq == freq:
                self.min_freq += 1

        new_freq = freq + 1
        self.key_map[key][1] = new_freq
        self.freq_map.setdefault(new_freq, OrderedDict())[key] = None

    def get(self, key: int) -> int:
        if key not in self.key_map:
            return -1
        self._touch(key)
        return self.key_map[key][0]

    def put(self, key: int, value: int) -> None:
        if self.capacity <= 0:
            return

        if key in self.key_map:
            self.key_map[key][0] = value
            self._touch(key)
            return

        if len(self.key_map) >= self.capacity:
            evict_bucket = self.freq_map[self.min_freq]
            evict_key, _ = evict_bucket.popitem(last=False)
            if not evict_bucket:
                del self.freq_map[self.min_freq]
            del self.key_map[evict_key]

        self.key_map[key] = [value, 1]
        self.freq_map.setdefault(1, OrderedDict())[key] = None
        self.min_freq = 1