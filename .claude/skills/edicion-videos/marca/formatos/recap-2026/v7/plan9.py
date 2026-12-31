# mismas tomas aprobadas, menos cantidad y ordenadas segun la voz
import plan8 as p8
from plan8 import V
_i=[19,5,24,6,7,1,3,67,2,10,18,11,4,8,17,21,16,34,28,37,26,27,14,15,39,13,33,36,9,30,25,43,12,   # invierno
 45,47,48,62,46,49,50,55,70,59,56,54,51,64,72,78,77,53,58,65,81,60,76,82]                        # verano
assert len(set(_i))==len(_i)==57
X=[p8.X[0]]+[p8.X[i] for i in _i]+[p8.X[-1]]
