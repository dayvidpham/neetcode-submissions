class Manifest :
    TOKEN_start = "__START__"
    TOKEN_end = "__END__"
    TOKEN_sep = ","
    TOKEN_start_to_end = ":"
    
    def __init__(self, strs: List[str]) -> Manifest:
        self._build_manifest(strs)

    def _build_manifest(self, strs: List[str]) -> str:
        cursor = 0
        self.manifest = [] # holds beg:end running cursor positions as if no manifest existed
        self.body = strs

        for i, s in enumerate(strs):
            s_len = len(s)
            s_pos = str(s_len)
            self.manifest.append((cursor, cursor+s_len))
            cursor += s_len
    
    def to_string(self) -> str:
        header = Manifest.TOKEN_start
        if not self.manifest:
            return Manifest.TOKEN_start + Manifest.TOKEN_end

        for i_range in self.manifest:
            header += Manifest.TOKEN_start_to_end.join(map(str, i_range)) + Manifest.TOKEN_sep
        header = header[:-1] # clip last comma
        header += Manifest.TOKEN_end

        return header + "".join(self.body) 
    
    @staticmethod
    def extract_body(s: str) -> list[tuple[int, int]]:
        has_no_body = len(s) == len(Manifest.TOKEN_start) + len(Manifest.TOKEN_end)
        if has_no_body:
            return []

        header_end = s.find(Manifest.TOKEN_end)
        header = s[len(Manifest.TOKEN_start):header_end]
        body = s[header_end+len(Manifest.TOKEN_end):]

        items = header.split(",")
        results = []
        for item in items:
            pair = item.split(":")
            beg = int(pair[0])
            end = int(pair[1])
            s = body[beg:end]
            results.append(s)
        
        return results

class Solution:

    def encode(self, strs: List[str]) -> str:
        # upfront: include index/manifest that tells us exactly where each string is, how long it is.
        return Manifest(strs).to_string()

    def decode(self, s: str) -> List[str]:
        return Manifest.extract_body(s)
