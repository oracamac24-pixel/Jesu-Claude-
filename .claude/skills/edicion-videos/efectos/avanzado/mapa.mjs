// node mapa.mjs CARPETA lon1 lat1 lon2 lat2   (usa paquetes npm instalados en CARPETA)
import {createRequire} from 'module';import fs from 'fs';import path from 'path';
const [,,c,...n]=process.argv,d=path.resolve(c),[a,b,e,f]=n.map(Number),r=createRequire(d+'/x.js');
const {geoMercator,geoPath}=r('d3-geo'),T=r('topojson-client'),w=r('world-atlas/countries-50m.json');
const pr=geoMercator().center([(a+e)/2,(b+f)/2]).translate([540,960]).scale(1000),p1=pr([a,b]),p2=pr([e,f]),k=Math.min(9000,830000/Math.hypot(p1[0]-p2[0],p1[1]-p2[1]));
pr.scale(k).clipExtent([[-1600,-1500],[2700,3400]]);const p=geoPath(pr).digits(1);
fs.writeFileSync(d+'/map.json',JSON.stringify({land:p(T.merge(w,w.objects.countries.geometries)),bord:p(T.mesh(w,w.objects.countries,(x,y)=>x!==y)),desde:pr([a,b]),hasta:pr([e,f])}));
