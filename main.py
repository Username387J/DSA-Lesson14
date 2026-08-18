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
        cc=[]
        for i in range(self.V):
            visited.append(False)
        for v in range(self.V):
            if visited[v]==False:
                temp=[]
                cc.append(self.DFSutil(temp,v,visited))
        return cc
            

g=Graph(5)
g.addedge(1,0)
g.addedge(2,3)
g.addedge(3,4)
cc=g.connectComp()
print("The following connected components are:")
print(cc)
print("The number of connected components are:",len(cc))













