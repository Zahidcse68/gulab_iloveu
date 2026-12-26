from pathlib import Path
import base64,io,webbrowser,sys
root=Path(__file__).resolve().parent
exec((root/'gulab.py').read_text(encoding='utf-8-sig').split('ink = strip')[0])
def texture():
    a=np.zeros((2048,2048),np.uint8)
    for i in range(56):
        a[i*36:i*36+32]=strip(i*5)[:,:2048]
    line=lettering('i love u   may apko pyar krta ho   may chu choon love')
    for i in range(0,56,7):
        a[i*36:i*36+32]=np.tile(np.pad(line,((0,0),(0,24))),(1,4))[:,:2048]
    buf=io.BytesIO()
    Image.fromarray(a).save(buf,'PNG')
    return base64.b64encode(buf.getvalue()).decode()
html=r"""<!doctype html><meta charset=utf-8><title>Gulab • I love you</title>
<style>body{margin:0;background:radial-gradient(ellipse at 50% 40%,#341421,#09050c 73%);color:#e0bec7;font:14px system-ui;overflow:hidden}canvas{touch-action:none;cursor:grab}footer{position:absolute;bottom:3%;width:100%;text-align:center}button{background:#321420;color:white;border:1px solid #905162;border-radius:22px;padding:8px 16px;margin-left:14px;cursor:pointer}</style>
<style>body{background:#0c050d}#original{position:absolute;inset:0;width:100%;height:calc(100% - 74px);object-fit:contain;transform-origin:center;touch-action:none;cursor:grab}footer{z-index:2;display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:7px;bottom:12px}button{margin:0;padding:9px 13px}#bar{accent-color:#ff5376;width:min(20vw,180px)}#panel{display:flex;align-items:center;gap:6px;background:#180b14ed;padding:6px;border-radius:30px}output{width:45px}#mode{background:#a12246}</style>
<img id="original" draggable="false" src="data:image/png;base64,ORIGINALROSE">
<footer><div id="panel"><button id="minus" aria-label="Zoom out">−</button><input id="bar" aria-label="Zoom" type="range" min="50" max="600" value="100"><button id="plus" aria-label="Zoom in">+</button><output id="value">100%</output></div><button id="reset">Reset</button><button id="mode">View 3D</button><button hidden id="spin">Rotate</button></footer>
<script>LIBRARY</script><script>
const T=THREE,scene=new T.Scene(),cam=new T.PerspectiveCamera(36,1,.05,100),renderer=new T.WebGLRenderer({alpha:true,antialias:true,preserveDrawingBuffer:true})
document.body.prepend(renderer.domElement)
renderer.setPixelRatio(Math.min(devicePixelRatio,2))
onresize=()=>{renderer.setSize(innerWidth,innerHeight);cam.aspect=innerWidth/innerHeight;cam.updateProjectionMatrix()};onresize()
const rose=new T.Group();scene.add(rose)
const letters=new T.TextureLoader().load('data:image/png;base64,TEXTURE')
letters.wrapS=letters.wrapT=T.RepeatWrapping;letters.anisotropy=8
function surface(fn,n,m,color,scale,k){
 let pos=[],uv=[],idx=[]
 for(let j=0;j<=m;j++)for(let i=0;i<=n;i++){
 let u=i/n,v=j/m,a=j*(n+1)+i
 pos.push(...fn(u,v));uv.push(u*scale*1.85+k*.127,v*.64+k*.18)
 if(i<n&&j<m)idx.push(a,a+1,a+n+1,a+1,a+n+2,a+n+1)
 }
 let g=new T.BufferGeometry()
 g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(idx);g.computeVertexNormals()
 let mat=new T.MeshStandardMaterial({color,side:T.DoubleSide,roughness:.68,bumpMap:letters,bumpScale:.006})
 mat.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\nfloat ink=texture2D(bumpMap,vBumpMapUv).r; diffuseColor.rgb *= 0.001+ink*1.35; diffuseColor.rgb+=vec3(.12,.022,.035)*ink;')}
 rose.add(new T.Mesh(g,mat))
}
const {sin,cos,pow,PI}=Math
for(let k=0;k<36;k++){
 let f=k/35,theta=2.4*k,reach=.09+2.48*pow(f,1.48),height=2.67-1.12*f*f+.09*sin(k*4)
 surface((u,t)=>{
 let w=2*u-1,a=theta+w*(1.47-.42*f)+.44*t+.21*w*w
 let lip=t**6,ruffle=.065*sin(7*w+k)+.032*sin(14*w+2*k)
 let r=reach*(.085+.61*sin(t*1.64)+.305*t**5)+(.12+.14*f)*lip
 r*=1-.28*w*w-.38*w**6+.16*w+.045*sin(4*w+k)*t
 let y=-.85+height*(1.55*t-.55*t*t)-(.29+.26*f)*w*w*t+lip*(ruffle-.32*f+.13*cos(4*w+k))
 return [r*sin(a),y,r*cos(a)]
 },72,44, new T.Color().setHSL(.974+.014*sin(k),.89,.29+.15*f),.22+.93*f,k)
}
function stem(t){return new T.Vector3(.19*sin(5*t),-.7-4.5*t,.1*sin(6*t))}
let curve=new T.CatmullRomCurve3(Array.from({length:30},(_,i)=>stem(i/29)))
rose.add(new T.Mesh(new T.TubeGeometry(curve,60,.064,12,false),new T.MeshStandardMaterial({color:0x387539})))
for(let k=0;k<3;k++){
 let p=stem(.43+.19*k),a=.7+k*2.8
 surface((u,t)=>{
 let w=2*u-1,b=w*.61*sin(PI*t)**.85*(1+.024*sin(110*t)),r=t*2.25
 return [p.x+r*cos(a)-b*sin(a),p.y+.85*t+.41*sin(PI*t)-.35*Math.abs(b)+.5*b,p.z+r*sin(a)+b*cos(a)]
 },28,90,0x418537,.4,k)
}
scene.add(new T.HemisphereLight(0xffe3ee,0x855169,1.1))
for(let [x,y,z,c,i] of [[4,7,3,0xffeee6,2.1],[-4,3,-4,0xffbbc4,3],[-5,1,4,0xc8dbff,.8]]){
 let l=new T.DirectionalLight(c,i);l.position.set(x,y,z);scene.add(l)}
let yaw=0,pitch=.85,dist=11.6,run=false,drag=false,el=renderer.domElement,btn=document.querySelector('#spin')
function play(b){run=b;btn.textContent=b?'Pause':'Rotate'}
btn.onclick=()=>play(!run)
el.onpointerdown=e=>{drag=true;el.setPointerCapture(e.pointerId);play(false)}
el.onpointermove=e=>{if(drag){yaw+=e.movementX*.009;pitch=Math.max(-1.45,Math.min(1.55,pitch+e.movementY*.009))}}
el.onlostpointercapture=()=>drag=false
const get=id=>document.getElementById(id),pic=get('original'),bar=get('bar')
let flat=true,z=1,x=0,y=0
function zoom(n){
 z=Math.min(flat?6:3.5,Math.max(.5,n))
 bar.max=flat?600:350;bar.value=Math.round(z*100);get('value').textContent=bar.value+'%'
 dist=2+(11.6-2)/z
 pic.style.transform='translate('+x+'px,'+y+'px) scale('+z+')'
}
function reset(){x=y=yaw=0;pitch=.85;zoom(1);play(false)}
get('reset').onclick=reset
get('plus').onclick=()=>zoom(z+.25)
get('minus').onclick=()=>zoom(z-.25)
bar.oninput=()=>zoom(bar.value/100)
get('mode').onclick=()=>{flat=!flat;pic.hidden=!flat;btn.hidden=flat;get('mode').textContent=flat?'View 3D':'Original';reset()}
onwheel=e=>{e.preventDefault();zoom(z*Math.exp(-e.deltaY*.001)) }
pic.onpointerdown=e=>pic.setPointerCapture(e.pointerId)
pic.onpointermove=e=>{if(pic.hasPointerCapture(e.pointerId)){x+=e.movementX;y+=e.movementY;zoom(z)}}
pic.ondblclick=el.ondblclick=reset
let clock=new T.Clock()
renderer.setAnimationLoop(()=>{el.style.visibility=flat?"hidden":"visible";let dt=clock.getDelta();if(flat)return;if(run)yaw+=dt*.19
rose.rotation.y=yaw
let target=-Math.min(1.25,Math.max(0,(dist-6)*.25)),d=dist/Math.min(1,cam.aspect*1.15)
cam.position.set(0,target+d*sin(pitch),d*cos(pitch));cam.lookAt(0,target,0);renderer.render(scene,cam)})
</script>"""
out=root/'Gulab3D.html'
out.write_text(html.replace('ORIGINALROSE',base64.b64encode((root/'gulab.png').read_bytes()).decode()).replace('TEXTURE',texture()).replace('LIBRARY',(root/'gulab-three.js').read_text()),encoding='utf8')
if '--test' not in sys.argv:webbrowser.open(out.as_uri())


