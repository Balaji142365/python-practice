l=[[1,2,3],[4,6,8],[9,1,8]]
k=sorted(l, key = lambda x: x[2] )
print(k)


k=[7,8,6,3,5,4,2,1]
m=sorted(k, key = lambda x: x%3)
print(m)


k=[{"name": "balaji","marks":35},
   {"name": "mani","marks":65},
   {"name": "pavan","marks":90},
   {"name": "sarvani","marks":0}]
m=sorted(k,key=lambda x: x["name"])
print(m)

l=[ { "name":"milk", "price":}
    { "name":""}]