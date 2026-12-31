// Lazy 3D turntable. The hat and optional hand-built object echo a personal mark.
function makeTurntable(T,RoundedBoxGeometry,design){
 const {coat,trim,skin,hair}=design;
 const white=0xfff4d9,black=0x191938,gold=0xffb122;
 const renderer=new T.WebGLRenderer({alpha:true,antialias:true,preserveDrawingBuffer:true});
renderer.setSize(640,640);
let scene=new T.Scene(),cam=new T.OrthographicCamera(-2.24,2.24,2.24,-2.24,.1,100);
cam.position.set(0,3.04,12);cam.lookAt(0,2.08,0);
let root;
scene.add(new T.HemisphereLight(0xfff8f1,0xffdcde,1.55));
function light(x,y,z,c,i){let l=new T.DirectionalLight(c,i);l.position.set(x,y,z);scene.add(l)}
light(-5,8,4,0xffedd6,2.25);light(6,3,1,0xc2dcff,1.1);light(2,4,-5,0xfff1df,3.2);

 const sphere=new T.SphereGeometry(1,40,24);
function shape(g,c,x,y,z,p=root,rough=.5){let m=new T.Mesh(g,new T.MeshStandardMaterial({color:c,roughness:rough}));m.position.set(x,y,z);p.add(m);return m}
function ball(c,x,y,z,a,b=a,d=a,p=root){let m=shape(sphere,c,x,y,z,p);m.scale.set(a,b,d);return m}
function cube(c,x,y,z,w,h,d,r=.06,p=root){return shape(new RoundedBoxGeometry(w,h,d,4,r),c,x,y,z,p)}
function cord(c,pts,r,p=root){return shape(new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(a=>new T.Vector3(...a))),22,r,10),c,0,0,0,p)}
function ring(c,x,y,z,r,t,p=root){return shape(new T.TorusGeometry(r,t,12,56),c,x,y,z,p)}

 function make(){
 if(root)scene.remove(root);root=new T.Group();scene.add(root);
 
 cube(black,0,.63,0,.9,.47,.61,.17);
 cube(trim,0,1.24,-.53,1.12,1.12,.55,.19);
 cube(coat,0,1.13,-.811,.81,.52,.1,.05);
 cube(white,0,1.11,-.844,.77,.44,.09,.04);
 for(let k=-1;k<2;k++)ball(coat,k*.17,1.12,-.9,.049);
 cube(trim,0,1.68,-.8,.74,.07,.07);
 ball(coat,0,1.24,0,.74,.78,.56);
 
 cube(white,0,1.2,.546,.038,.76,.035);
 ring(trim,0,1.49,.557,.06,.024);
 for(let i of [-1,1]){
  cube(black,i*.31,.57,0,.5,.65,.54,.18);
  cube(white,i*.35,.245,.134,.62,.423,.94,.2);
  cube(0x343354,i*.35,.099,.13,.65,.183,.962,.09);
  cube(trim,i*.35,.275,.49,.31,.12,.184);
  for(let j of [0,1]) cube(coat,i*.35,.418-j*.039,.282+j*.117,.24,.042,.064);
  ball(coat,i*.678,1.31,.076,.267,.471,.30).rotation.z=i*.37;
  ball(white,i*.781,1.046,.236,.234,.172,.268);
  ball(skin,i*.783,.955,.37,.192,.20,.21);
  cord(hair,[[i*.54,.84,.385],[i*.533,1.38,.43],[i*.47,1.81,.14],[i*.41,1.76,-.53]],.074);
  cube(gold,i*.534,1.255,.493,.159,.105,.056);
 }
 
 const pen=new T.Group();root.add(pen);pen.position.set(.94,1,.4);pen.rotation.z=-.32;pen.rotation.x=.2;
 if(design.prop==='pencil'){
  shape(new T.CylinderGeometry(.089,.089,1.32,10),gold,0,.21,0,pen);
  shape(new T.ConeGeometry(.091,.223,10),white,0,.98,0,pen);
  shape(new T.ConeGeometry(.039,.1,10),black,0,1.054,0,pen);
  ball(trim,0,-.47,0,.091,.118,.091,pen);
  shape(new T.CylinderGeometry(.095,.095,.08,20),white,0,-.36,0,pen);
 }else for(const [type,col,x,y,z,a,b,c,rz=0] of design.prop){
  const color=({coat,trim,hair,white,gold,black})[col]??col;
  const m=type==='box'?cube(color,x,y,z,a,b,c,Math.min(.04,a/4,b/4,c/4),pen):
   type==='ring'?ring(color,x,y,z,a,b,pen):ball(color,x,y,z,a,b,c,pen);
  m.rotation.z=rz
 }
 ball(skin,.864,1.01,.548,.128,.101,.11);
 const head=new T.Group();root.add(head);head.position.y=2.612;head.rotation.z=.068;
 ball(hair,0,.017,-.12,1.136,1.081,1.028,head);
 ball(skin,0,-.149,.177,1.057,.875,.923,head);
 ball(skin,0,-.222,1.074,.075,.056,.045,head);
 cord(0x5c2730,[[-.126,-.37,1.066],[0,-.424,1.062],[.126,-.37,1.066]],.021,head);
 for(let i of [-1,1]){
  ball(skin,i*1.006,-.207,.184,.19,.228,.156,head);
  ball(0xff7c6a,i*.592,-.301,.909,.162,.079,.042,head).rotation.y=i*.57;
  ball(black,i*.385,-.123,1.032,.088,.143,.049,head);
  ball(white,i*.385-.015,-.07,1.078,.025,.028,.01,head);
  ball(hair,i*.414,.132,.969,.105,.026,.032,head).rotation.z=i*-.14;
  if(design.glasses)ring(0x262039,i*.397,-.104,1.115,.328,.025,head).rotation.y=i*.125;
  ball(hair,i*.907,.22,.51,.212,.52,.16,head).rotation.z=i*.20;
  if(!design.phones)continue;
  ball(black,i*1.117,-.029,0,.19,.417,.405,head);
  ball(white,i*1.233,-.029,0,.162,.356,.354,head);
  ball(trim,i*1.339,-.029,0,.091,.241,.24,head);
  ball(white,i*1.42,-.029,0,.02,.08,.08,head);
 }
 if(design.glasses)cord(black,[[-.09,-.074,1.157],[0,-.047,1.17],[.09,-.074,1.157]],.021,head);
 for(let [x,y,a,l] of [[-.69,.38,-.5,.22],[-.366,.52,-.88,.291],[.12,.56,-.72,.266],[.529,.438,.655,.246],[.795,.38,.42,.19]])ball(hair,x,y,.947-x*x*.41,l,.392,.146,head).rotation.z=a;
 ball(coat,0,.718,-.076,1.189,.663,1.102,head);
 ball(trim,0,1.375,-.084,.185,.153,.184,head);
 let cuff=new T.Group();head.add(cuff);cuff.position.set(0,.707,.018);cuff.rotation.x=-.026;
 ball(coat,0,0,0,1.201,.278,1.12,cuff);
 for(let k=0;k<72;k++){
 let a=k*Math.PI/36;
 ball(coat,1.18*Math.sin(a),-.014,1.096*Math.cos(a),.066,.19,.065,cuff)}
 cube(white,0,0,1.137,.735,.363,.106,.052,cuff);

 const patch=canvas(256),ctx=patch.getContext('2d');
 ctx.translate(128,128);ctx.scale(.96,.96);ctx.lineCap=ctx.lineJoin='round';
 ctx.strokeStyle=trim;ctx.lineWidth=17;ctx.stroke(new Path2D(book.award.mark));
 const texture=new T.CanvasTexture(patch);texture.colorSpace=T.SRGBColorSpace;
 const mark=new T.Mesh(new T.PlaneGeometry(.37,.37),new T.MeshBasicMaterial({map:texture,transparent:true,depthWrite:false}));
 mark.position.set(0,0,1.195);cuff.add(mark)
 }
 make();
 return k=>{root.rotation.y=(k-3)*Math.PI/36;renderer.render(scene,cam);return renderer.domElement.toDataURL('image/webp',.93)}
}

