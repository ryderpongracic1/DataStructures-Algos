class Solution:
    def simplifyPath(self, path: str) -> str:
        segments = path.split('/')
        res = []

        for seg in segments:

            # empty seg: was split '/'
            # . is current dir: nothing changes
            if not seg or seg == '.':
                continue

            # .. is parent dir
            elif seg == '..':
                # pop most recent dir unless root
                if res:
                    res.pop()
                continue

            # valid dir name
            else:
                res.append(seg)

        return '/' + '/'.join(res)