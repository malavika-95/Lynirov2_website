(function () {
  'use strict';
  const root = document.getElementById('lily-demo');
  if (!root) return;
  const cues = [{"speaker":"Lily","stage":0,"text":"Hi James! I'm Lily, your AI onboarding specialist. How's your morning going?","start":0,"end":5.34},{"speaker":"James","stage":0,"text":"Busy, as usual. I've got another meeting in about ten minutes.","start":5.34,"end":9.15},{"speaker":"Lily","stage":1,"text":"Let's make this easy. I'll share my workspace. I've reviewed your onboarding checklist. Four team members and a thirty-day onboarding plan, right?","start":9.15,"end":17.7},{"speaker":"James","stage":1,"text":"Oh, make that five. Sarah joined on Monday. She's our new implementation specialist.","start":17.7,"end":22.96},{"speaker":"Lily","stage":2,"text":"Nice! I've prepared Sarah's invitation for your approval. And here's your workflow: kickoff, information collection, implementation, and go-live.","start":22.96,"end":32.46},{"speaker":"James","stage":2,"text":"Wait, hang on. Where's the customer training?","start":32.46,"end":35.11},{"speaker":"Lily","stage":3,"text":"Good catch. Should training happen before or after implementation?","start":35.11,"end":39.79},{"speaker":"James","stage":3,"text":"After implementation, before they go live.","start":39.79,"end":42.7},{"speaker":"Lily","stage":4,"text":"Done. I've added training as its own milestone. Give me a second, I'm double-checking the assignments. Interesting. Your checklist assigns training to Implementation, but your handbook says Customer Success. Which is right?","start":42.7,"end":58.15},{"speaker":"James","stage":4,"text":"Oh! Customer Success. We changed that a few weeks ago. I forgot to update the checklist.","start":58.15,"end":63.93},{"speaker":"Lily","stage":5,"text":"No problem. I've corrected the owner and flagged the outdated document. Your five milestones are ready for review. Sarah's invitation is still waiting for your approval.","start":63.93,"end":73.54},{"speaker":"James","stage":5,"text":"Seriously? That's all you need from me?","start":73.54,"end":75.93},{"speaker":"Lily","stage":6,"text":"For now, yes. Here's your summary, the changes we made, and the two items for your team. You have a few minutes back before your meeting.","start":75.93,"end":83.94},{"speaker":"James","stage":6,"text":"I could get a coffee!","start":83.94,"end":85.72},{"speaker":"Lily","stage":6,"text":"Absolutely. Enjoy it, James.","start":85.72,"end":88.46}];
  const duration = 88.46;
  const $ = id => document.getElementById(id);
  const play = $('ld-play'), seek = $('ld-seek'), time = $('ld-time'), audio = $('ld-audio');
  const milestones = $('ld-milestones'), events = $('ld-events'), summary = $('ld-summary');
  const note = $('ld-audio-note'), chapters = Array.from(root.querySelectorAll('[data-scene]'));
  const stages = ['Getting started','Reviewing setup','Workflow drafted','Training discussed','Checking instructions','Ready for review','Session complete'];
  let position=0, playing=false, audioReady=false, frame=0, stamp=0, active=-1, finishedLogged=false;
  const waveform = root.querySelector('.ld-wave');
  [18,30,49,24,56,33,61,38,20,51,65,29,49,21,35,17,25,45,20,12].forEach((h,i)=>{
    const bar=document.createElement('span');
    bar.style.setProperty('--h',h+'px');bar.style.setProperty('--delay',-(i%7)*.12+'s');waveform.append(bar);
  });
  cues.forEach(c=>{
    const p=document.createElement('p'), b=document.createElement('strong');
    b.textContent=c.speaker+': ';p.append(b,document.createTextNode(c.text));$('ld-transcript-text').append(p);
  });
  seek.max=String(duration);
  function format(s){const n=Math.floor(s);return Math.floor(n/60)+':'+String(n%60).padStart(2,'0');}
  function track(event){window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:event,demo_channel:'lily_flagship',demo_type:'concept_preview'});}
  function createMilestone(name,owner,index,added){
    const li=document.createElement('li'), n=document.createElement('span'), content=document.createElement('span');
    n.className='ld-order';n.textContent=index+1;content.textContent=name;li.append(n,content);
    if(owner){const span=document.createElement('span');span.className='ld-owner';span.textContent=owner;content.append(span);}
    if(added)li.classList.add('ld-added');milestones.append(li);
  }
  function event(title,body,kind){
    const item=document.createElement('div'), b=document.createElement('b');
    item.className='ld-event'+(kind?' ld-'+kind:'');b.textContent=title;item.append(b,document.createTextNode(body));events.append(item);
  }
  function state(index){
    const cue=cues[index];const stage=cue.stage;
    $('ld-state').textContent=stages[stage];
    $('ld-work-sub').textContent=stage>=1?"James's team · 30-day onboarding":"James's team · Draft workflow";
    milestones.replaceChildren();events.replaceChildren();summary.hidden=stage<6;
    $('ld-empty').hidden=stage>=2;
    if(stage<2){event(stage===0?'Session opened':'Checklist reviewed',stage===0?'Lily is preparing the session.':'Team size and onboarding duration confirmed.');}
    if(stage>=2){
      const rows=[['Kickoff','Implementation'],['Information collection','Implementation'],['Implementation','Implementation']];
      if(stage>=4)rows.push(['Customer training',stage>=5?'Customer Success':(index>=8?'Owner needs confirmation':'Implementation')]);
      rows.push(['Go-live','Implementation']);
      rows.forEach((r,i)=>createMilestone(r[0],r[1],i,stage>=4&&r[0]==='Customer training'));
      event('Sarah’s invitation','Awaiting your approval.','alert');
      if(stage>=4&&stage<5)event('Training owner conflict','Checklist: Implementation. Handbook: Customer Success.','alert');
      if(stage>=5){event('Training owner corrected','Customer Success confirmed.','ok');event('Outdated document flagged','Team to update the onboarding checklist.','alert');}
      if(stage>=6)event('Session recap prepared','Five milestones and two follow-up items.','ok');
    }
    chapters.forEach((btn,i)=>btn.setAttribute('aria-current',String(i===(stage>=6?3:stage>=4?2:stage>=2?1:0))));
  }
  function render(t){
    position=Math.max(0,Math.min(duration,t));seek.value=position;
    time.textContent=format(position)+' / '+format(duration);
    let index=cues.findIndex(c=>position<c.end);
    if(index<0)index=cues.length-1;
    if(index!==active){active=index;const cue=cues[index];$('ld-speaker').textContent=cue.speaker;$('ld-caption').textContent=cue.text;state(index);}
    if(position>=duration){stop();play.textContent='Replay preview';if(!finishedLogged){track('demo_complete');finishedLogged=true;}}
  }
  function stop(){
    playing=false;cancelAnimationFrame(frame);root.classList.remove('ld-playing');audio.pause();play.textContent=position>=duration?'Replay preview':'Play preview';
  }
  function tick(now){
    if(!playing)return;
    if(audioReady&&!audio.paused)render(audio.currentTime);
    else if(!audioReady){render(position+Math.max(0,(now-stamp)/1000));}
    stamp=now;if(playing)frame=requestAnimationFrame(tick);
  }
  async function start(){
    if(playing)return;
    if(position>=duration){render(0);finishedLogged=false;}
    if(audioReady){
      try{audio.currentTime=position;await audio.play();}
      catch(e){audioReady=false;note.textContent='Captioned preview · audio unavailable';}
    }
    playing=true;root.classList.add('ld-playing');play.textContent='Pause';stamp=performance.now();
    frame=requestAnimationFrame(tick);track('demo_start');
  }
  function jump(t){
    if(audioReady)audio.currentTime=Math.min(t,audio.duration||duration);
    if(t<duration)finishedLogged=false;
    stamp=performance.now();render(t);
  }
  play.addEventListener('click',()=>playing?stop():start());
  seek.addEventListener('input',()=>jump(Number(seek.value)));
  chapters.forEach(b=>b.addEventListener('click',()=>{
    const cue=cues.find(c=>c.stage===Number(b.dataset.scene));if(cue)jump(cue.start);
  }));
  audio.addEventListener('ended',()=>render(duration));
  audio.addEventListener('error',()=>{audioReady=false;note.textContent='Captioned preview · recording pending';stamp=performance.now();});
  audio.addEventListener('loadedmetadata',()=>{
    if(Math.abs(audio.duration-duration)>1){note.textContent='Captioned preview · audio timing mismatch';return;}
    audioReady=true;note.textContent='AI-generated sample recording · 1:28';
  });
  // Set the source only after the final MP3 is uploaded. This draft works with captions alone.
  const audioSource=root.dataset.audio;
  if(audioSource)audio.src=audioSource;
  render(0);
})();
