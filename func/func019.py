"""functions for day018 hurst 2"""
import random as rm
import colorgram as clg






def create_list_colors_from_pic(pct:str, num_clrs:int) -> list:
    """extract colors from picture and return as RGB"""
    colors = clg.extract(pct, num_clrs)
    clrs = []
    for col in colors:
        c = col.rgb
        tup = ()
        i = 0
        for i in range(3):
            tup += (c[i],)
        clrs.append(tup)
    return clrs



def change_direction(pnt:dict, inp_mth:int, angl:int) -> int:
    """reverse direction"""
    methods = pnt.get("methods") # {1:[0, 90, 180], 2: [90, 0, 270]}
    mth = {}
    mth = methods[inp_mth]
    print(mth)
    print(mth[angl])
    return mth[angl]

def pintar_dots(obj, qty:int, dt_sz:int, clr:list, stps:int) -> None:
    """pintar X dots"""
    x = 0
    for _ in range(qty):
        obj.dot(dt_sz, rm.choice(clr))
        x += 1
        if x < qty - 1:
            obj.forward(stps)

def define_heading(cur_hd: int) -> int:
    """identify main drawing direction"""
    if cur_hd == 0:
        return 2
    return 0
