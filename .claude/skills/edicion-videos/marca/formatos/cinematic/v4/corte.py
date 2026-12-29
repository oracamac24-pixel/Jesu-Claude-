# (clip, desde, pulsos, escena, ev o None=auto, zoom, cx, cy)
T='''151 0.0 2 casa
151 3.3 .5 casa
151 8.35 .5 casa
152 1.2 .5 casa
152 5.6 .5 casa
153 2.9 1 casa
153 7.1 .5 casa
155 1.85 1 casa None 1.5 .08 0
156 13.3 .5 casa
157 1.0 .5 casa
157 2.2 .5 casa
156 8.5 .5 casa -.4
156 12.0 .5 casa
156 15.3 .5 casa -.4
158 3.0 1 casa
160 0.9 .5 casa -.3
162 10.1 .5 casa
162 11.4 .5 casa
163 26.8 .5 casa
159 2.0 .5 casa
166 4.0 .5 casa
167 10.2 .5 casa
167 17.1 1 casa -.35
167 19.1 .5 casa
156 17.4 .5 casa -.4
159 12.3 .5 casa
158 4.7 .5 casa -.4
169 0.5 1 calle
171 5.6 .5 local
171 9.0 .5 local None 2 .38 .45
172 2.0 1 calle
173 1.6 1 calle
177 0.2 1 calle -.25
178 3.0 .5 calle
176 9.2 .5 calle .3
186 2.0 .5 calle
186 7.7 .5 calle
187 1.7 1 calle 1.1
187 3.5 .5 calle 1.0
182 2.0 .5 calle
181 1.55 .5 calle .45
184 1.5 .5 calle
185 3.5 .5 calle
177 2.88 .5 calle -.25
186 13.35 .5 calle .2
189 8.0 .5 calle
192 6.0 .5 calle -.3
188 2.5 .5 calle
194 2.0 .5 calle
195 4.2 .5 calle
196 10.0 .5 calle
201 17.0 .5 calle
198 5.0 .5 calle
200 8.0 .5 calle
202 3.0 .5 calle
203 2.2 .5 calle
203 8.6 1.5 mall .15
203 15.0 .5 mall
210 0.4 .5 mall
210 8.2 .5 mall
211 3.0 1 mall
211 4.7 .5 mall -.35
204 1.5 .5 mall
215 5.0 .5 mall
209 4.0 .5 mall
229 3.0 1 mall -.1
237 1.6 .5 mall -.35
237 3.8 .5 mall -.35
241 1.9 1 mall -.7
241 3.1 .5 mall -.75
244 1.0 .5 mall
245 0.6 1 mall -.1
245 4.0 .5 mall -.15
246 8.0 .5 mall -.15
247 1.75 2 mall -.45'''
S=[]
for l in T.split('\n'):
    p=l.split()+['None','1','.5','.5'][max(0,len(l.split())-4):]
    S.append((p[0],float(p[1]),float(p[2]),p[3],None if p[4]=='None' else float(p[4]),float(p[5]),float(p[6]),float(p[7])))
# efecto de entrada por indice, y tomas con rampa de velocidad
FX={3:'zoom',5:'barrido',15:'zoom',19:'barrido',27:'flash',30:'zoom',32:'barrido',37:'zoom',41:'barrido',45:'zoom',49:'barrido',52:'zoom',56:'flash',58:'zoom',60:'barrido',65:'flash',68:'zoom',71:'barrido',74:'zoom'}
RAMPA={18:2.5,19:3,31:3,35:2.5,45:3,46:2.5,47:3,50:4,54:3,56:4,59:2}
if __name__=='__main__':print(len(S),sum(s[2] for s in S))
