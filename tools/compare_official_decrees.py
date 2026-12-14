#!/usr/bin/env python3
"""Download official Gazette and Government-signed decrees; extract and compare page text.
All source URLs are official Government domains recorded in this script.
"""
from __future__ import annotations
import csv, hashlib, json, os, re, subprocess, sys, tempfile
from pathlib import Path
from difflib import SequenceMatcher
import requests
from pypdf import PdfReader
from docx import Document

OUT=Path("comparison-output"); OUT.mkdir(exist_ok=True)
SOURCES={
 "ND252_GAZETTE_PDF":"https://g7.cdnchinhphu.vn/api/download/stream?Url=tm-8mq6BhNw0NbrKRhTDAaHMpvrqWaeHuYm7lW3HNfzTzww8Myg35dDL_fJB4izwaJVtTUJPtqt6_lxqg89MBI0GaS3S7q7Z0so8asAuUrNwCM80lUTBDMvNeS_VyjPTwXMEjMpluSiOrHAy0jQ1Ww~~&file_name=2026_401_252%2f2026%2fN%c4%90-CP.pdf",
 "ND252_GAZETTE_DOCX":"https://g7.cdnchinhphu.vn/api/download/stream?Url=tm-8mq6BhNw0NbrKRhTDAaHMpvrqWaeHuYm7lW3HNfzTzww8Myg35dDL_fJB4izwaJVtTUJPtqt6_lxqg89MBMkYgJAT23aknfloFQEI8QQ16iiK8xwUPWMXl4LvVIo98sTMEh8SAVTSWMjITbfuYw~~&file_name=2026_401_252%2f2026%2fN%c4%90-CP.docx",
 "ND252_SIGNED_PDF":"https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/7/252-ndcp.signed.pdf",
 "ND253_GAZETTE_PDF":"https://g7.cdnchinhphu.vn/api/download/stream?Url=tm-8mq6BhNw0NbrKRhTDAaHMpvrqWaeHuYm7lW3HNfzTzww8Myg35dDL_fJB4izwaJVtTUJPtqt6_lxqg89MBE9w0Ahp0jaBu4h67G-24sWp0vNKOhoNM41e76JjAiCSnMVqA239VFpOTCZLrY_ZaQ~~&file_name=2026_402_253%2f2026%2fN%c4%90-CP.pdf",
 "ND253_GAZETTE_DOCX":"https://g7.cdnchinhphu.vn/api/download/stream?Url=tm-8mq6BhNw0NbrKRhTDAaHMpvrqWaeHuYm7lW3HNfzTzww8Myg35dDL_fJB4izwaJVtTUJPtqt6_lxqg89MBMWfZRHuL9JemxEZaVy4dwquNShFdicIRy2L4yED4zEmESB4aunW0v1ZvfNIceefOQ~~&file_name=2026_402_253%2f2026%2fN%c4%90-CP.docx",
 "ND253_SIGNED_PDF":"https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/7/253m-ndcp.signed.pdf",
}
def norm(s):
 s=(s or "").lower().replace("\u00ad","")
 s=re.sub(r"\s+"," ",s)
 s=re.sub(r"[^0-9a-zà-ỹđ]+","",s)
 return s
def download(name,url):
 p=OUT/(name+(".docx" if "DOCX" in name else ".pdf"))
 r=requests.get(url,timeout=120,headers={"User-Agent":"Mozilla/5.0 official-document-audit/1.0"})
 r.raise_for_status()
 p.write_bytes(r.content)
 return p,hashlib.sha256(r.content).hexdigest(),r.headers.get("content-type","")
def pdf_pages(path,label):
 reader=PdfReader(str(path),strict=False)
 pages=[]
 for i,page in enumerate(reader.pages):
  txt=page.extract_text() or ""
  method="TEXT"
  if len(norm(txt))<80:
   prefix=OUT/f"{label}_page_{i+1:03d}"
   try:
    subprocess.run(["pdftoppm","-f",str(i+1),"-l",str(i+1),"-r","220","-png","-singlefile",str(path),str(prefix)],check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    img=Path(str(prefix)+".png")
    if img.exists():
     proc=subprocess.run(["tesseract",str(img),"stdout","-l","vie+eng"],check=True,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
     if len(norm(proc.stdout))>len(norm(txt)): txt=proc.stdout
     method="OCR" if txt else "NO_TEXT"
   except Exception as e:
    method="OCR_FAILED:"+type(e).__name__
  pages.append({"page":i+1,"text":txt,"method":method,"chars":len(txt)})
 return pages
def docx_text(path):
 d=Document(str(path))
 bits=[p.text for p in d.paragraphs]
 for t in d.tables:
  for row in t.rows:
   bits.append(" | ".join(c.text for c in row.cells))
 return "\n".join(bits)
def compare_pages(a,b,doc):
 n=max(len(a),len(b))
 rows=[]
 for i in range(n):
  x=a[i] if i<len(a) else None; y=b[i] if i<len(b) else None
  if x and y and norm(x["text"]) and norm(y["text"]):
   score=SequenceMatcher(None,norm(x["text"]),norm(y["text"])).ratio()
   status="MATCH" if score>=0.96 else ("REVIEW" if score>=0.80 else "DIFFERENT")
  else: score=0.0; status="UNVERIFIABLE"
  rows.append({"document":doc,"page_gazette":i+1 if x else None,"page_signed":i+1 if y else None,"status":status,"similarity":round(score,4),"gazette_method":x["method"] if x else "MISSING","signed_method":y["method"] if y else "MISSING","gazette_chars":x["chars"] if x else 0,"signed_chars":y["chars"] if y else 0})
 return rows
def main():
 meta=[]; pdf={}
 for name,url in SOURCES.items():
  try:
   p,sha,ct=download(name,url)
   rec={"source":name,"url":url,"download":"OK","bytes":p.stat().st_size,"sha256":sha,"content_type":ct,"local_file":p.name}
   if name.endswith("_PDF"):
    pdf[name]=pdf_pages(p,name)
    rec["pages"]=len(pdf[name])
    rec["pages_ocr"]=sum(1 for x in pdf[name] if x["method"]=="OCR")
    (OUT/(name+"_extracted.json")).write_text(json.dumps(pdf[name],ensure_ascii=False,indent=2),encoding="utf-8")
   else:
    txt=docx_text(p); rec["paragraph_text_chars"]=len(txt)
    (OUT/(name+"_extracted.txt")).write_text(txt,encoding="utf-8")
   meta.append(rec)
  except Exception as e:
   meta.append({"source":name,"url":url,"download":"FAILED","error":repr(e)})
 allrows=[]
 for dec in ("ND252","ND253"):
  g=dec+"_GAZETTE_PDF"; s=dec+"_SIGNED_PDF"
  if g in pdf and s in pdf: allrows.extend(compare_pages(pdf[g],pdf[s],dec))
 with (OUT/"page_comparison.csv").open("w",newline="",encoding="utf-8-sig") as f:
  w=csv.DictWriter(f,fieldnames=["document","page_gazette","page_signed","status","similarity","gazette_method","signed_method","gazette_chars","signed_chars"]); w.writeheader(); w.writerows(allrows)
 (OUT/"download_manifest.json").write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding="utf-8")
 lines=["# BIÊN BẢN TRÍCH XUẤT VÀ ĐỐI CHIẾU NĐ252/NĐ253","", "Generated by GitHub Actions from official Government endpoints only.",""]
 for m in meta:
  lines.append(f"## {m['source']}")
  lines.append(f"- Download: {m['download']}")
  if m['download']=="OK":
   lines += [f"- Bytes: {m['bytes']}",f"- SHA-256: {m['sha256']}",f"- Pages: {m.get('pages','N/A')}",f"- OCR pages: {m.get('pages_ocr','N/A')}",f"- Extracted text chars: {m.get('paragraph_text_chars','N/A')}"]
  else: lines.append(f"- Error: {m.get('error')}")
  lines.append("")
 lines += ["## Kết quả đối chiếu PDF theo trang","", "| Văn bản | Trang | Trạng thái | Similarity | Phương pháp |","|---|---:|---|---:|---|"]
 for r in allrows:
  lines.append(f"| {r['document']} | {r['page_gazette']} ↔ {r['page_signed']} | {r['status']} | {r['similarity']:.4f} | {r['gazette_method']} / {r['signed_method']} |")
 lines += ["","MATCH chỉ là tương đồng văn bản sau chuẩn hóa, không tự động xác nhận tính pháp lý, chữ ký số hoặc dấu. REVIEW/DIFFERENT/UNVERIFIABLE bắt buộc kiểm tra thủ công. DOCX được trích xuất và lưu riêng; đối chiếu DOCX với PDF cần xem khác biệt dàn trang, không coi pagination Word là pagination PDF.",""]
 (OUT/"REPORT.md").write_text("\n".join(lines),encoding="utf-8")
 print(json.dumps({"manifest":meta,"compared_pages":len(allrows),"counts":{k:sum(1 for x in allrows if x["status"]==k) for k in ("MATCH","REVIEW","DIFFERENT","UNVERIFIABLE")}},ensure_ascii=False))
if __name__=="__main__": main()
