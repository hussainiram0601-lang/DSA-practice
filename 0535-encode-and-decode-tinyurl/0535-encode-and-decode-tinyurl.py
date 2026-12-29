class Codec:
    def __init__(self):
        self.enMap ={}
        self.deMap = {}
        self.base = "https://tinyurl/"
    def encode(self, longUrl: str) -> str:
        """Encodes a URL to a shortened URL.
        """
        if longUrl not in self.enMap:
            shortUrl = self.base + str(len(self.enMap)+1)
            self.enMap[longUrl] = shortUrl
            self.deMap[shortUrl] = longUrl
        return self.enMap[longUrl]
        

    def decode(self, shortUrl: str) -> str:
        """Decodes a shortened URL to its original URL.
        """
        return self.deMap[shortUrl]
        

# Your Codec object will be instantiated and called as such:
# codec = Codec()
# codec.decode(codec.encode(url))