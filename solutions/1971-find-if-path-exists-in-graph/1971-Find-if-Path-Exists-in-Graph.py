class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        if source==destination:
            return True
        par=list(range(n))
        for a , b in edges:
            while par[a]!=a:
                a=par[a]
            while par[b]!=b:
                b=par[b]
            if a>b:
                par[a]=b 
            else:
                par[b]=a
        while par[source]!=source:
            source=par[source]
        while par[destination]!=destination:
            destination=par[destination]
        return source==destination       