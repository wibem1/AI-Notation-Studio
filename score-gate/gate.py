"""Native score gate 1.0.0. Never uploads private scores; runs wherever MuseScore is available."""
import argparse, hashlib, json, os, subprocess, sys, zipfile
from pathlib import Path
from fractions import Fraction
from collections import Counter
import xml.etree.ElementTree as ET

def require(ok, msg):
    if not ok:
        raise ValueError(msg)

def run(cmd):
    return subprocess.check_output([str(x) for x in cmd], stderr=subprocess.STDOUT,
        env={**os.environ, "QT_QPA_PLATFORM":"offscreen","MU_QT_QPA_PLATFORM":"offscreen"},
        timeout=180).decode(errors="replace")

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def signature(p):
    root=ET.parse(p).getroot()
    require(root.tag=="score-partwise", "Only unnamespaced partwise MusicXML supported")
    require(not root.findall(".//transpose"), "Transposing instruments need independent validation")
    require(not root.findall(".//grace"), "Grace notes need independent validation; not silently ignored")
    parts=[]
    for part in root.findall("part"):
        measures=[]
        div=1
        meter=None
        for m in part.findall("measure"):
            pos=Fraction(0)
            last=Fraction(0)
            maxpos=Fraction(0)
            notes=Counter()
            for e in m:
                if e.tag=="attributes":
                    if e.find("divisions") is not None:
                        div=int(e.findtext("divisions"))
                        require(div>0,"Invalid divisions")
                    if e.find("time") is not None:
                        t=e.find("time")
                        require(len(t.findall("beats"))==1,"Complex meter unsupported")
                        meter=Fraction(int(t.findtext("beats"))*4,int(t.findtext("beat-type")))
                elif e.tag in ("backup","forward"):
                    pos+=Fraction(int(e.findtext("duration")),div)*(-1 if e.tag=="backup" else 1)
                    require(pos>=0,"Negative cursor")
                    maxpos=max(maxpos,pos)
                elif e.tag=="note":
                    dur=Fraction(int(e.findtext("duration")),div)
                    require(dur>0,"Invalid duration")
                    chord=e.find("chord") is not None
                    onset=last if chord else pos
                    if not chord:
                        last=pos
                        pos+=dur
                    maxpos=max(maxpos,onset+dur)
                    if e.find("rest") is None:
                        pitch=e.find("pitch")
                        require(pitch is not None,"Unpitched note unsupported")
                        midi=12*(int(pitch.findtext("octave"))+1)+{"C":0,"D":2,"E":4,"F":5,"G":7,"A":9,"B":11}[pitch.findtext("step")]+Fraction(pitch.findtext("alter","0"))
                        ties=tuple(sorted(t.attrib["type"] for t in e.findall("tie")))
                        notes[(str(onset),str(dur),str(midi),e.findtext("staff","1"),ties)]+=1
            require(meter is not None,"Missing meter")
            require(maxpos==meter or (m.get("implicit")=="yes" and 0<maxpos<=meter),f"Measure {m.get('number')}: {maxpos} vs {meter}")
            measures.append((str(maxpos),notes))
        require(measures,"Empty part")
        parts.append(measures)
    require(parts,"No parts")
    return parts

def validate(engine, source, candidate, out):
    out.mkdir(parents=True,exist_ok=False)
    report={"gate":"1.0.0","status":"FAILED","visual_review":"PENDING","source_sha256":sha(source),"candidate_sha256":sha(candidate)}
    try:
        version=run([engine,"--version"])
        report["engine"]=version.strip()
        require("4.7.6" in version,"Wrong MuseScore version")
        native=out/"candidate.mscz"
        roundtrip=out/"roundtrip.musicxml"
        pdf=out/"control.pdf"
        for target,inp in [(native,candidate),(roundtrip,native),(pdf,native)]:
            run([engine,"-o",target,inp])
            require(target.is_file() and target.stat().st_size>0,f"Missing {target.name}")
        with zipfile.ZipFile(native) as z:
            require(z.testzip() is None,"Bad MSCZ")
            names=[n for n in z.namelist() if n.endswith(".mscx")]
            require(len(names)==1,"Ambiguous MSCX")
            require(ET.fromstring(z.read(names[0])).find(".//Score/Staff/Measure") is not None,"Missing measures")
        require(signature(source)==signature(roundtrip),"Note/timing/staff/tie signature differs")
        info=run(["pdfinfo",pdf])
        require("MuseScore" in info,"Not a native MuseScore PDF")
        run(["pdftoppm","-r","120","-png",pdf,out/"page"])
        pages=sorted(out.glob("page-*.png"))
        count=int(next(line.split(":",1)[1] for line in info.splitlines() if line.startswith("Pages:")))
        require(count>0 and len(pages)==count,"Missing rendered pages")
        report.update(status="TECHNICAL_PASS_VISUAL_PENDING",native_sha256=sha(native),pdf_sha256=sha(pdf),pages={p.name:sha(p) for p in pages})
    except Exception as e:
        report["error"]=str(e)
        raise
    finally:
        (out/"report.json").write_text(json.dumps(report,indent=2),encoding="utf-8")

def self_test(engine,out):
    out.mkdir(parents=True,exist_ok=False)
    xml="""<?xml version="1.0"?><score-partwise version="3.1"><part-list><score-part id="P1"><part-name>Piano</part-name></score-part></part-list><part id="P1"><measure number="1"><attributes><divisions>4</divisions><key><fifths>0</fifths></key><time><beats>4</beats><beat-type>4</beat-type></time><clef><sign>G</sign><line>2</line></clef></attributes><note><pitch><step>C</step><octave>4</octave></pitch><duration>16</duration><type>whole</type></note></measure></part></score-partwise>"""
    good=out/"reference.musicxml"; good.write_text(xml)
    bad=out/"wrong.musicxml"; bad.write_text(xml.replace("<step>C</step>","<step>D</step>"))
    short=out/"short.musicxml"; short.write_text(xml.replace("<duration>16</duration>","<duration>12</duration>"))
    try:
        signature(short)
    except ValueError:
        pass
    else:
        raise AssertionError("Short measure accepted")
    validate(engine,good,good,out/"positive")
    try:
        validate(engine,good,bad,out/"negative")
    except ValueError as e:
        require("signature differs" in str(e),"Negative case failed for wrong reason")
    else:
        raise AssertionError("Changed pitch accepted")

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("mode",choices=["self-test","validate"])
    p.add_argument("engine",type=Path)
    p.add_argument("paths",type=Path,nargs="+")
    a=p.parse_args()
    if a.mode=="self-test":
        self_test(a.engine,*a.paths)
    else:
        validate(a.engine,*a.paths)
