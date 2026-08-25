class Graph:
    def __init__(self,V):
        self.V=V
        #create adjacency list
        self.adj=[[]for i in range(V)]

    def addedge(self,v,w):
        self.adj[v].append(w)
        self.adj[w].append(v)

    def DFSutil(self,temp,v,visited):
        visited[v]=True
        temp.append(v)
        for i in self.adj[v]:
            if visited[i]==False:
                temp=self.DFSutil(temp,i,visited)
        return temp

    def connectComp(self):
        visited=[]
        #stores the highest connection
        max_size=0

        for i in range(self.V):
            visited.append(False)
        for v in range(self.V):
            if visited[v]==False:
                temp=[]
                temp=self.DFSutil(temp,v,visited)

                #key thing
                if len(temp)>max_size:
                    max_size=len(temp)

        return max_size


g=Graph(5)
g.addedge(0,1)
g.addedge(1,2)
g.addedge(3,4)

cc=g.connectComp()
print(cc)