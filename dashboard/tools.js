function tools(n){
 const panel=document.createElement('section')
 view.prepend(panel)
 if(n===2||n===5){
 panel.innerHTML=(n===2?'<select id=model></select><select id=method></select>':'<select id=particles></select>')+' Δv <input id=eps type=number min=0 max=1 step=.001 value=0><button id=run>Run echo</button><canvas id=chart width=860 height=330></canvas><input id=frame type=range min=0 value=0><button id=animate>Animate</button><pre id=output></pre>'
 if(n===2){choices('model',rows.map(r=>r.case));$('model').onchange=()=>choices('method',[0,3,4].includes(+$('model').value)?['rk4','euler','verlet','symplectic']:['rk4','euler']);$('model').onchange()}
 else choices('particles',[2,10,50,100,500,1000])
 $('run').onclick=async()=>{
 clearInterval(timer)
 const sel=id=>$(id).selectedOptions[0].text
 let data=JSON.parse(await get('compute?eps='+encodeURIComponent($('eps').value)+'&'+(n===2?'model='+$('model').value+'&method='+sel('method'):'particles='+sel('particles'))))
 let frames=n===2?[...data.F,...data.R]:data.frames
 let g=$('chart').getContext('2d')
 $('output').textContent=JSON.stringify(n===2?{...data.metrics,initialEnergy:data.energy[0],endEnergy:data.energy.at(-1)}:{fidelity:data.fidelity,initialBits:data.entropy[0],endBits:data.entropy.at(-1),error:data.error.at(-1)},null,2)
 let slider=$('frame');slider.max=Math.max(0,frames.length-1);slider.value=0
 function draw(){
 g.clearRect(0,0,860,330);let i=+slider.value
 g.fillStyle=i<frames.length/2?'#1f66a6':'#df7600'
 if(!frames.length){g.fillText('Large ensemble · error vs reverse step',20,20);let max=Math.max(...data.error,1e-14);data.error.forEach((v,j)=>g.fillRect(10*j,320-v*270/max,5,4));return}
 if(n===5){for(let [x,y] of frames[i]){g.beginPath();g.arc(430+x*60,160+y*60,6,0,7);g.fill()}return}
 for(let [x,v] of frames.slice(0,i+1))g.fillRect(210+x*100,160-v*100,3,3)
 g.fillText('q vs velocity',15,20)
 let x=620,y=85;for(let j=0;j<frames[i].length;j+=2){let q=frames[i][j];g.beginPath();g.moveTo(x,y);x+=105*Math.sin(q);y+=105*Math.cos(q);g.lineTo(x,y);g.stroke();g.beginPath();g.arc(x,y,9,0,7);g.fill()}
 }
 slider.oninput=draw;$('animate').onclick=()=>{clearInterval(timer);timer=setInterval(()=>{slider.value++;draw();if(slider.value===slider.max)clearInterval(timer)},25)};draw()
 };$('run').click()
 }
 if(n===3){
 panel.innerHTML=['q','p','m','w'].map((k,i)=>`<label><input type=checkbox checked id=c${i}>${k}</label>`).join('')+'<button id=save>Save</button><button id=load>Restore selected</button><button id=all>Restore all</button><button id=next>Branch + step</button><pre id=branch></pre>'
 let u=[0,1,0,0],snap=u.slice(),history=[]
 function log(){history.push(u.slice());$('branch').textContent=JSON.stringify({snap,u,physicalEqual:u[0]===snap[0]&&u[1]===snap[1],history})}
 $('next').onclick=()=>{u=[u[0]+u[1],u[1],u[2]+1,1];log()};$('save').onclick=()=>{snap=u.slice();log()};$('load').onclick=()=>{u=u.map((x,i)=>$('c'+i).checked?snap[i]:x);log()};$('all').onclick=()=>{u=snap.slice();log()};log()
 }
 panel.insertAdjacentHTML('beforeend',`<p><a href="../research/EXPERIMENT_REGISTRY.csv">CSV</a> · <a href="../figures/0${n}.png">PNG</a> · <a href="../reports/final/FINAL_RESEARCH_REPORT.html">گزارش نهایی</a></p>`)
}
