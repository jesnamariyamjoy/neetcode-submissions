class Solution:
    BASE62 = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

    def __init__(self):
        self.counter = 0
        self.id_to_url = {}
        self.url_to_id = {}

    def _to_base62(self, num: int) -> str:
        if num == 0:
            return self.BASE62[0]
        chars = []
        while num > 0:
            num, rem = divmod(num, 62)
            chars.append(self.BASE62[rem])
        return "".join(reversed(chars))

    def encode(self, longUrl: str) -> str:
        if longUrl in self.url_to_id:
            key = self.url_to_id[longUrl]
        else:
            self.counter += 1
            key = self._to_base62(self.counter)
            self.url_to_id[longUrl] = key
            self.id_to_url[key] = longUrl
        return f"http://tinyurl.com/{key}"

    def decode(self, shortUrl: str) -> str:
        key = shortUrl.rsplit("/", 1)[-1]
        return self.id_to_url[key]