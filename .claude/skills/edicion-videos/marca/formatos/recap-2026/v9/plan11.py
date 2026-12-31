# v8: sin subtitulos, a la medida de la voz sin silencios
import plan8 as p8
from plan8 import V
_i=[19,5,24,7,1,3,2,67,10,18,11,4,8,17,21,16,34,28,37,26,14,15,13,33,36,9,30,25,43,12,   # invierno
 47,48,45,62,46,50,49,55,70,59,56,54,64,72,78,77,53,58,65,76,82]                          # verano, desde "En verano"
assert len(set(_i))==len(_i)==51
X=[p8.X[0]]+[p8.X[i] for i in _i]+[p8.c('IMG_5703M',.05,'L',4)]
