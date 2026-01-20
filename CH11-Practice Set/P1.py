class _2d_vector :
    def __init__(self, x, y):
        self.x = x
        self.y = y

    
class _3d_vector(_2d_vector):
    def __init__(self, z):
        self.z = z 
    

a  =_3d_vector("4k")
a.x = "5i"
a.y = "6j"
print(a.x, a.y, a.z)