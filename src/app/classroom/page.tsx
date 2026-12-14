'use client';
import {ChangeEvent, useEffect, useRef, useState} from 'react';
import Link from 'next/link';
import {ArrowRight, Check, Upload} from 'lucide-react';

const API=process.env.NEXT_PUBLIC_API_BASE_URL||'http://localhost:8000';
type SavedVideo={name:string;url:string};

export default function Classroom(){
  const [video,setVideo]=useState<SavedVideo|null>(null);
  const [loading,setLoading]=useState(true);
  const [uploading,setUploading]=useState(false);
  const [error,setError]=useState('');
  const [done,setDone]=useState(false);
  const [notes,setNotes]=useState('');
  const [savedNotes,setSavedNotes]=useState(false);
  const inputRef=useRef<HTMLInputElement>(null);

  useEffect(()=>{
    setDone(localStorage.getItem('rag-academy-video')==='true');
    setNotes(localStorage.getItem('rag-academy-video-notes')||'');
    void loadVideo();
  },[]);

  async function loadVideo(){
    try{
      const response=await fetch(`${API}/api/classroom/video`,{cache:'no-store'});
      const data=await response.json();
      if(!response.ok)throw new Error(data.detail?.message||'Could not load the saved video.');
      setVideo(data.video?{...data.video,url:data.video.url.startsWith('http')?data.video.url:`${API}${data.video.url}`} :null);
    }catch(e){setError(e instanceof Error?e.message:'Could not connect to video storage.')}
    finally{setLoading(false)}
  }

  async function uploadVideo(event:ChangeEvent<HTMLInputElement>){
    const file=event.target.files?.[0];event.target.value='';if(!file)return;
    if(!file.type.startsWith('video/')){setError('Choose a video file.');return}
    if(file.size>50*1024*1024){setError('The selected video exceeds the 50 MB limit for persistent Supabase storage.');return}
    const token=window.prompt('Enter the one-time site upload token configured by the site administrator.');
    if(!token)return;
    setUploading(true);setError('');
    const form=new FormData();form.append('file',file);
    try{
      const response=await fetch(`${API}/api/classroom/video`,{method:'POST',headers:{'X-Upload-Token':token},body:form});
      const data=await response.json();
      if(!response.ok)throw new Error(data.detail?.message||'Video upload failed.');
      await loadVideo();
    }catch(e){setError(e instanceof Error?e.message:'Video upload failed.')}
    finally{setUploading(false)}
  }

  function saveNotes(){localStorage.setItem('rag-academy-video-notes',notes);setSavedNotes(true);setTimeout(()=>setSavedNotes(false),1600)}
  function markComplete(){const next=!done;setDone(next);localStorage.setItem('rag-academy-video',String(next))}

  return <main className="wrap"><div className="page-top"><div className="eyebrow">RAG ACADEMY / MASTERCLASS 01</div><h1>Understanding the intelligence behind RAG.</h1><p>A beginner masterclass with Shivam Tomar. Watch the lesson, explore its notes, and follow linked ideas in the article.</p></div><div className="content-layout"><aside className="side-card"><h4>Lesson guide</h4><p className="muted">Chapters and timestamps will be added after the recording is available.</p><Link className="chapter-link" href="/learn">Read the learning article →</Link><button className="lab-button" onClick={markComplete}>{done?<><Check size={14}/> Completed</>:'Mark lesson complete'}</button><div className="notice">Completion is saved only in this browser.</div></aside><section className="content-card"><div className="eyebrow">BEGINNER MASTERCLASS · SHIVAM TOMAR</div><div className="masterclass-player">{video?<video key={video.url} src={video.url} controls playsInline preload="metadata" aria-label="RAG Academy masterclass video"/>:<div className="video-unavailable"><h2>{loading?'Loading your saved video…':'Add your masterclass video'}</h2>{!loading&&<><p>Select your recording once to save it for everyone. Recommended runtime: <b>15:20</b>. Videos must be under 20 minutes and 50 MB on the free storage plan.</p><label className="video-upload-button"><Upload size={15}/>{uploading?'Uploading…':'Choose a video'}<input ref={inputRef} type="file" accept="video/mp4,video/webm,video/quicktime,video/x-matroska" onChange={uploadVideo} disabled={uploading}/></label></>}</div>}</div>
      {error&&<div className="study-error" role="alert">{error}</div>}
      <h3>Personal notes</h3><p className="muted">Notes are stored locally in this browser.</p><textarea className="field" rows={6} value={notes} onChange={e=>setNotes(e.target.value)} placeholder="Write down questions or ideas to revisit…"/><button className="lab-button" onClick={saveNotes}>{savedNotes?'Saved ✓':'Save notes'}</button><div className="row" style={{justifyContent:'space-between',marginTop:24}}><Link href="/learn" className="text-link">← Continue learning</Link><Link href="/assessment" className="text-link">Practice what you learned <ArrowRight size={14}/></Link></div></section></div></main>
}
