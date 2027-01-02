var $=function(s){return document.querySelector(s)},all=function(s){return document.querySelectorAll(s)};
all('[data-open]').forEach(function(b){b.onclick=function(){document.getElementById(b.dataset.open).showModal()}});
all('[data-img]').forEach(function(b){b.onclick=function(){var i=$('#view img');i.src=b.querySelector('img').src;i.alt=b.dataset.img;$('#view h3').textContent=b.dataset.img;$('#view').showModal()}});
all('dialog').forEach(function(d){d.querySelector('.x').onclick=function(){d.close()};d.onclick=function(e){if(e.target===d)d.close()}});
setTimeout(function(){if(!$('dialog[open]'))$('#hello').showModal()},1200);
var still=matchMedia('(prefers-reduced-motion:reduce)').matches;
var words=['AI & Data Science student','Python, Java and C programmer','Web technology learner'],w=0,n=0,dir=1;
function type(){n+=dir;$('.type').textContent=words[w].slice(0,n)+'_';var t=dir>0?80:35;if(n===words[w].length){dir=-1;t=1500}else if(n===0){dir=1;w=(w+1)%words.length}setTimeout(type,t)}
var c=$('canvas'),x=c.getContext('2d'),P=[];for(var i=0;i<45;i++)P.push([Math.random(),Math.random(),(Math.random()-.5)/900,(Math.random()-.5)/900]);
function draw(){var W=c.width=c.clientWidth,H=c.height=c.clientHeight;x.fillStyle=x.strokeStyle=getComputedStyle(document.body).getPropertyValue('--acc');P.forEach(function(p){p[0]=(p[0]+p[2]+1)%1;p[1]=(p[1]+p[3]+1)%1;x.beginPath();x.arc(p[0]*W,p[1]*H,3,0,7);x.fill();P.forEach(function(q){if(Math.hypot((p[0]-q[0])*W,(p[1]-q[1])*H)<110){x.beginPath();x.moveTo(p[0]*W,p[1]*H);x.lineTo(q[0]*W,q[1]*H);x.stroke()}})});if(!still)requestAnimationFrame(draw)}
draw();if(!still)type();
