# meter --> km, cm, mm etc
def MeterToParameters(val):
    km=val/1000
    cm=val*100
    mm=val*1000
    return (km,cm,mm)