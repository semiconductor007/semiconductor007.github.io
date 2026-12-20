const theme=document.querySelector('#theme'), root=document.documentElement
function setTheme(dark){
  root.classList.toggle('dark',dark)
  theme.setAttribute('aria-pressed',String(dark))
}
try{setTheme(localStorage.theme==='dark')}catch{}
theme.onclick=()=>{
  setTheme(!root.classList.contains('dark'))
  try{localStorage.theme=root.classList.contains('dark')?'dark':'light'}catch{}
}
const filters = document.querySelectorAll('[data-filter]')
filters.forEach(button => button.onclick = () => {
  filters.forEach(item => item.setAttribute('aria-pressed', String(item === button)))
  document.querySelectorAll('[data-category]').forEach(card => {
    card.hidden = button.dataset.filter !== '全部' && button.dataset.filter !== card.dataset.category
  })
})
document.querySelector('#print')?.addEventListener('click', () => window.print())

// Draw each sprite at its native pixel resolution.
let ctx
const ink='#192340',blue='#8ba3ff',shade='#536aca',light='#d7e5ff',mint='#83ffd1',pink='#ff91ab',gold='#ffcb54',white='#fffdf0'
function rect(x,y,w,h,c=ink){ctx.fillStyle=c;ctx.fillRect(x,y,w,h)}
function box(x,y,w,h,c,b=1){
  rect(x+b,y,w-2*b,h)
  rect(x,y+b,w,h-2*b)
  rect(x+b,y+b,w-2*b,h-2*b,c)
}
function star(x,y,c=gold){
  rect(x-1,y-5,3,11);rect(x-5,y-1,11,3);rect(x-2,y-2,5,5)
  rect(x,y-4,1,9,c);rect(x-4,y,9,1,c);rect(x-1,y-1,3,3,c)
}
function smile(x,y,k,c){
  for(let dx of [-5,4])rect(x+dx*k,y,k,3*k,c)
  rect(x-3*k,y+3*k,k,k,c);rect(x+2*k,y+3*k,k,k,c);rect(x-2*k,y+4*k,4*k,k,c)
}
function leaves(x,y,s){
  for(let d of [-1,1]){
    for(let j=0;j<8;j++){
      const w=[6,9,11,11,10,9,7,4][j]
      const a=x+d*(11-j)*s, t=y+(j-8+(d<0?1:-2))*s
      rect(d<0?a:a-w*s,t,w*s,s)
      if(j>1&&j<6)rect(d<0?a+s:a-w*s+s,t,(w-2)*s,s,j<4?'#a0ed6b':'#47c581')
    }
  }
  rect(x-1,y-3*s,2,8*s)
}
function desktop(blink){
  ctx=document.querySelector('#desk').getContext('2d')
  ctx.clearRect(0,0,168,116)
  rect(10,91,148,5,'#b4baea');rect(27,96,116,4,'#c5caf1');rect(48,100,76,6,'#c5caf1')
  star(25,32);star(139,22,pink);star(153,48);star(39,13,blue)
  rect(12,48,5,1);rect(14,46,1,5);rect(123,9,3,3,blue)
  // Cable and computer case
  rect(113,76,19,2);rect(130,77,2,12);rect(121,88,10,2);rect(120,89,2,6)
  box(46,68,75,24,shade,2);box(45,68,65,24,blue,2)
  rect(47,71,61,4,shade);rect(47,87,61,3,shade)
  box(52,78,10,6,mint);rect(67,79,3,3);rect(80,78,24,3);rect(97,83,6,2)
  for(let i=0;i<3;i++)rect(111+i*3,77,1,8)
  box(55,64,54,8,shade,2)
  box(44,13,78,56,shade,2);rect(47,15,72,3,blue)
  box(43,13,68,56,blue,2);rect(46,15,62,2,white);rect(45,17,2,46,light)
  rect(46,64,62,3,shade)
  for(let i=0;i<3;i++)rect(113+i*2,23,1,15)
  box(50,20,54,40,light,2);box(51,20,53,39,'#263858',2)
  rect(53,22,49,3);rect(53,25,2,30)
  for(let y=27;y<57;y+=4)rect(55,y,47,1,'#2e4264')
  rect(58,27,7,1,'#7795c2');rect(57,28,1,4,'#7795c2')
  if(blink){rect(66,37,5,2,mint);rect(85,37,5,2,mint);rect(74,45,8,2,mint)}
  else smile(78,33,2,mint)
  rect(62,42,6,2,pink);rect(88,42,6,2,pink);rect(95,61,6,2,mint)
  // Keyboard, mouse and coffee
  box(49,92,59,8,light,2);box(46,97,65,7,shade,2)
  rect(49,96,59,4,light)
  for(let i=0;i<11;i++)rect(52+5*i,95,4,2,shade)
  for(let i=0;i<12;i++)rect(49+5*i,98,4,2,shade)
  rect(65,98,23,2,ink)
  box(116,93,14,9,blue,2);rect(118,95,10,3,light);rect(122,94,2,3)
  box(142,76,12,12,white,2);box(130,73,18,20,white,2);rect(132,75,14,3,'#995a45');rect(132,89,14,2,'#f7b184')
  rect(136,81,6,4,pink);rect(138,85,2,2,pink)
  for(let i=0;i<2;i++){rect(135+i*5,66,2,5,'#969cc3');rect(137+i*5,62,2,5,'#969cc3')}
  leaves(26,65,1);leaves(26,72,1)
  box(16,74,21,19,'#ef8367',2);box(13,72,27,7,'#ffb57c',2);rect(19,80,3,9,'#ffd09d')
}
if(document.querySelector("#desk")) {
desktop(false)
if(!matchMedia('(prefers-reduced-motion: reduce)').matches)setInterval(()=>{desktop(true);setTimeout(()=>desktop(false),150)},4300)
}
document.querySelectorAll('.art canvas').forEach(canvas=>{
  const i=Number(canvas.dataset.sprite)
  ctx=canvas.getContext('2d')
  rect(21,44,38,2,'#18244429');star(13,19);star(67,34,white)
  if(i===1){
    leaves(40,26,2);box(26,32,28,12,'#a96a49',2);box(24,28,32,8,'#6ad865',2)
    rect(26,30,28,2,'#baf569');rect(30,37,4,2,'#ffc07c');rect(44,39,5,2,'#784535')
  }else if(i===3){
    box(22,9,36,34,white,2)
    for(let j=0;j<9;j++)rect(26+10*(j%3),13+9*Math.floor(j/3),8,7,[blue,shade,pink,gold,mint,ink][(j*5)%6])
  }else if(i===5){
    box(18,10,38,30,'#293652',2)
    rect(20,12,34,5,pink);rect(20,17,34,2)
    for(let j=0;j<3;j++)rect(22+j*4,14,2,2)
    for(let j=0;j<5;j++)rect(24+2*(2-Math.abs(2-j)),23+2*j,3,2,mint)
    rect(33,31,5,2,white)
    for(let j=0;j<6;j++)box(51+j,33+j,6,6,gold)
    box(39,21,17,16,white,2)
    rect(46,24,3,6,shade);rect(46,31,3,2,shade)
  }else if(i===4){
    box(21,9,38,34,white,2)
    rect(23,11,34,5,gold)
    for(let j=0;j<3;j++)box(26+j*10,30-5*j,8,10+5*j,[pink,blue,mint][j])
  }else{
    box(20,11,41,32,'#293652',2);rect(22,13,37,6,blue);rect(22,19,37,2)
    for(let j=0;j<3;j++)rect(24+j*4,15,2,2,[pink,gold,mint][j])
    for(let j=0;j<5;j++)rect(28+2*(2-Math.abs(2-j)),25+2*j,3,2,mint)
    rect(39,33,11,2,white)
  }
})
