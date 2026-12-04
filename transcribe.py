import argparse,json,hashlib,re
from pathlib import Path
from urllib.parse import urlparse,parse_qs
import requests

def episode(url):
 p=urlparse(url)
 if p.hostname!="podcasts.apple.com":raise ValueError("Apple Podcasts URL required")
 show=re.search("/id([0-9]+)",p.path).group(1)
 target=parse_qs(p.query)["i"][0]
 r=requests.get("https://itunes.apple.com/lookup",params={"id":show,"entity":"podcastEpisode","limit":200,"country":"no"},timeout=30)
 r.raise_for_status()
 items=r.json()["results"]
 match=[x for x in items if str(x.get("trackId"))==target or f"i={target}" in x.get("trackViewUrl","")]
 if not match:raise ValueError("Episode not in Apple catalog")
 return match[0]

def main():
 p=argparse.ArgumentParser()
 p.add_argument("url")
 p.add_argument("--download-only",action="store_true")
 p.add_argument("--model",default="small")
 p.add_argument("--language",default=None,help="language code; default auto-detect")
 p.add_argument("--output",default="data")
 a=p.parse_args()
 info=episode(a.url)
 folder=Path(a.output)/str(info["trackId"]);folder.mkdir(parents=True,exist_ok=True)
 path=folder/"original.mp3"
 if not path.exists():
  with requests.get(info["episodeUrl"],stream=True,timeout=90) as r:
   r.raise_for_status()
   with path.open("wb") as f:
    for chunk in r.iter_content(262144):
     if chunk:f.write(chunk)
 meta={"source":a.url,"title":info["trackName"],"audio_url":info["episodeUrl"],"sha256":hashlib.sha256(path.read_bytes()).hexdigest()}
 (folder/"source.json").write_text(json.dumps(meta,ensure_ascii=False,indent=2))
 print("AUDIO",path,path.stat().st_size,flush=True)
 if a.download_only:return
 from faster_whisper import WhisperModel
 model=WhisperModel(a.model,device="cpu",compute_type="int8",cpu_threads=4,download_root=".models")
 segments,lang=model.transcribe(str(path),language=a.language,vad_filter=True,beam_size=5)
 data=[{"start":s.start,"end":s.end,"text":s.text.strip()} for s in segments]
 (folder/"transcript.json").write_text(json.dumps({"meta":meta,"model":a.model,"segments":data},ensure_ascii=False,indent=2))
 (folder/"transcript.txt").write_text("\n".join(f"[{x['start']:.1f}] {x['text']}" for x in data))
 print("TRANSCRIBED",len(data),folder,flush=True)

if __name__=="__main__":main()
