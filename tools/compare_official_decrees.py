#!/usr/bin/env python3
"""Reproducible extraction of official Gazette and Government-signed decrees."""
from __future__ import annotations
import csv, difflib, hashlib, json, os, re, subprocess, unicodedata, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from datetime import datetime, timezone
import requests
from pypdf import PdfReader
from docx import Document
from lxml import etree

ROOT=Path(os.environ.get("COMPARISON_OUTPUT","comparison-output"))
RUN_ID=os.environ.get("GITHUB_RUN_ID") or datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
OUT=ROOT/f"run-{RUN_ID}"
RAW=OUT/"raw_sources"; EX=OUT/"extraction"; OCR=EX/"ocr"; NATIVE=EX/"native"; DOCX=EX/"docx"
for p in (RAW,OCR,NATIVE,DOCX): p.mkdir(parents=True,exist_ok=True)
DPI=int(os.environ.get("OCR_DPI","180")); LANG=os.environ.get("TESSERACT_LANG","vie+eng"); PSM=int(os.environ.get("TESSERACT_PSM","6"))
SOURCES={
"ND252_GAZETTE_PDF":"https://g7.cdnchinhphu.vn/api/download/stream?Url=tm-8mq6BhNw0NbrKRhTDAaHMpvrqWaeHuYm7lW3HNfzTzww8Myg35dDL_fJB4izwaJVtTUJPtqt6_lxqg89MBI0GaS3S7q7Z0so8asAuUrNwCM80lUTBDMvNeS_VyjPTwXMEjMpluSiOrHAy0jQ1Ww~~&file_name=2026_401_252%2f2026%2fN%c4%90-CP.pdf",
"ND252_GAZETTE_DOCX":"https://g7.cdnchinhphu.vn/api/download/stream?Url=tm-8mq6BhNw0NbrKRhTDAaHMpvrqWaeHuYm7lW3HNfzTzww8Myg35dDL_fJB4izwaJVtTUJPtqt6_lxqg89MBMkYgJAT23aknfloFQEI8QQ16iiK8xwUPWMXl4LvVIo98sTMEh8SAVTSWMjITbfuYw~~&file_name=2026_401_252%2f2026%2fN%c4%90-CP.docx",
"ND252_SIGNED_PDF":"https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/7/252-ndcp.signed.pdf",
"ND253_GAZETTE_PDF":"https://g7.cdnchinhphu.vn/api/download/stream?Url=tm-8mq6BhNw0NbrKRhTDAaHMpvrqWaeHuYm7lW3HNfzTzww8Myg35dDL_fJB4izwaJVtTUJPtqt6_lxqg89MBE9w0Ahp0jaBu4h67G-24sWp0vNKOhoNM41e76JjAiCSnMVqA239VFpOTCZLrY_ZaQ~~&file_name=2026_402_253%2f2026%2fN%c4%90-CP.pdf",
"ND253_GAZETTE_DOCX":"https://g7.cdnchinhphu.vn/api/download/stream?Url=tm-8mq6BhNw0NbrKRhTDAaHMpvrqWaeHuYm7lW3HNfzTzww8Myg35dDL_fJB4izwaJVtTUJPtqt6_lxqg89MBMWfZRHuL9JemxEZaVy4dwquNShFdicIRy2L4yED4zEmESB4aunW0v1ZvfNIceefOQ~~&file_name=2026_402_253%2f2026%2fN%c4%90-CP.docx",
"ND253_SIGNED_PDF":"https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/7/253m-ndcp.signed.pdf",
"TT89_SIGNED_PDF":"https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/7/89-btc.signed.pdf",
"TT89_CORRECTION_SIGNED_PDF":"https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/9/dinh-chinh-tt-89-2026-btc.signed.pdf",
"QD2551_GAZETTE_PDF":"https://g7.cdnchinhphu.vn/api/download/stream?Url=tm-8mq6BhNw0NbrKRhTDAaHMpvrqWaeHuYm7lW3HNfzTzww8Myg35dDL_fJB4izwZVTG9Msw9g0y-hB5WdcdY-bzNSzhhmMRF-pupzOCI75AJEhl_B0giXuimpXWMfTjPkurU-kA0NDbUO8N9SCBpA~~&file_name=2026_524_2551%2FQ%C4%90-BTC.pdf"}
def sha256(p):
 h=hashlib.sha256()
 with open(p,"rb") as f:
  for b in iter(lambda:f.read(1024*1024),b""): h.update(b)
 return h.hexdigest()
def inspect_pdf_signature(path,label):
 report=EX/f"{label}_pdfsig.txt"
 try:
  proc=subprocess.run(["pdfsig",str(path)],check=False,text=True,stdout=subprocess.PIPE,
      stderr=subprocess.STDOUT,timeout=120)
  output=proc.stdout or ""
  report.write_text(output,encoding="utf-8")
  signature_count=len(re.findall(r"Signature #\d+",output))
  summary=[line.strip() for line in output.splitlines()
      if re.search(r"Signature Validation|Certificate Validation|Signing Time|Signer Certificate",line,re.I)]
  return {
   "probe":"PDFSIG_OUTPUT_CAPTURED",
   "exit_code":proc.returncode,
   "signature_count":signature_count,
   "summary":summary,
   "report_file":str(report.relative_to(OUT)),
   "certificate_chain_status":"NOT_TESTED",
   "revocation_status":"NOT_TESTED",
   "scope_note":"pdfsig output is evidence only; trusted chain, current revocation and trusted timestamp are not independently established."
  }
 except (FileNotFoundError,subprocess.TimeoutExpired) as e:
  report.write_text(repr(e),encoding="utf-8")
  return {
   "probe":"NOT_AVAILABLE_OR_TIMEOUT",
   "exit_code":None,
   "signature_count":None,
   "summary":[],
   "report_file":str(report.relative_to(OUT)),
   "certificate_chain_status":"NOT_TESTED",
   "revocation_status":"NOT_TESTED",
   "scope_note":repr(e)
  }

def download(name,url):
 p=RAW/(name+(".docx" if name.endswith("DOCX") else ".pdf"))
 if p.exists(): raise FileExistsError(f"Refusing to overwrite immutable source: {p}")
 r=requests.get(url,timeout=(20,180),headers={"User-Agent":"official-document-audit/2.0"})
 r.raise_for_status()
 if len(r.content)<1024: raise ValueError("Downloaded payload is unexpectedly small")
 tmp=p.with_suffix(p.suffix+".part"); tmp.write_bytes(r.content); tmp.replace(p)
 return p,sha256(p),r.headers.get("content-type",""),len(r.content)
def extract_docx(path):
 # Normalize backslash ZIP member paths in a derived copy only.
 normalized=DOCX/(path.stem+"_normalized.docx")
 with zipfile.ZipFile(path) as src, zipfile.ZipFile(normalized,"w",zipfile.ZIP_DEFLATED) as dst:
  seen=set()
  for info in src.infolist():
   name=info.filename.replace("\\","/")
   if name in seen: raise ValueError(f"Duplicate member after normalization: {name}")
   seen.add(name); zi=zipfile.ZipInfo(name,info.date_time); zi.compress_type=zipfile.ZIP_DEFLATED; zi.external_attr=info.external_attr
   dst.writestr(zi,src.read(info.filename))
 d=Document(str(normalized)); blocks=[]
 for i,p in enumerate(d.paragraphs): blocks.append({"kind":"paragraph","index":i,"style":p.style.name if p.style else None,"text":p.text})
 for ti,t in enumerate(d.tables):
  for ri,row in enumerate(t.rows): blocks.append({"kind":"table_row","table":ti,"row":ri,"cells":[c.text for c in row.cells]})
 for si,sec in enumerate(d.sections):
  for label,part in (("header",sec.header),("footer",sec.footer),("first_page_header",sec.first_page_header),("first_page_footer",sec.first_page_footer),("even_page_header",sec.even_page_header),("even_page_footer",sec.even_page_footer)):
   for pi,p in enumerate(part.paragraphs):
    if p.text.strip(): blocks.append({"kind":label,"section":si,"index":pi,"text":p.text})
   for ti,t in enumerate(part.tables):
    for ri,row in enumerate(t.rows): blocks.append({"kind":label+"_table_row","section":si,"table":ti,"row":ri,"cells":[c.text for c in row.cells]})
 ns={"w":"http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
 ordered=[]
 with zipfile.ZipFile(normalized) as z:
  for part,kind in (("word/footnotes.xml","footnote"),("word/endnotes.xml","endnote")):
   if part in z.namelist():
    root=etree.fromstring(z.read(part))
    for node in root.xpath(".//w:footnote|.//w:endnote",namespaces=ns):
     txt="".join(node.xpath(".//w:t/text()",namespaces=ns))
     if txt.strip(): blocks.append({"kind":kind,"id":node.get("{%s}id"%ns["w"]),"text":txt})
  root=etree.fromstring(z.read("word/document.xml")); body=root.find("{%s}body"%ns["w"])
  for node in body:
   tag=etree.QName(node).localname
   if tag=="p": ordered.append({"kind":"paragraph","text":"".join(node.xpath(".//w:t/text()",namespaces=ns))})
   elif tag=="tbl":
    rows=[]
    for tr in node.xpath("./w:tr",namespaces=ns):
     rows.append(["".join(tc.xpath(".//w:t/text()",namespaces=ns)) for tc in tr.xpath("./w:tc",namespaces=ns)])
    ordered.append({"kind":"table","rows":rows})
 out={"source_file":path.name,"source_sha256":sha256(path),"normalized_copy":normalized.name,"blocks":blocks,"body_order":ordered}
 (DOCX/(path.stem+"_extracted.json")).write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding="utf-8")
 flat2=[]
 for b in ordered:
  if b["kind"]=="paragraph": flat2.append(b["text"])
  else: flat2.extend(" | ".join(row) for row in b["rows"])
 (DOCX/(path.stem+"_extracted.txt")).write_text("\n".join(flat2),encoding="utf-8")
 return {"paragraphs":sum(b["kind"]=="paragraph" for b in blocks),"table_rows":sum(b["kind"]=="table_row" for b in blocks),"footnotes":sum(b["kind"]=="footnote" for b in blocks),"endnotes":sum(b["kind"]=="endnote" for b in blocks),"body_blocks":len(ordered),"text_chars":sum(map(len,flat2))}
def extract_pdf(path,label):
 reader=PdfReader(str(path),strict=False)
 native_texts=[]
 for i,page in enumerate(reader.pages):
  native=page.extract_text(extraction_mode="layout") or ""
  native_texts.append(native)
  (NATIVE/f"{label}_page_{i+1:03d}.txt").write_text(native,encoding="utf-8")
 def ocr_one(i):
  prefix=OCR/f"{label}_page_{i+1:03d}"
  subprocess.run(["pdftoppm","-f",str(i+1),"-l",str(i+1),"-r",str(DPI),"-gray","-png","-singlefile",str(path),str(prefix)],check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
  img=Path(str(prefix)+".png")
  tsv=subprocess.run(["tesseract",str(img),"stdout","-l",LANG,"--psm",str(PSM),"tsv"],check=True,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE).stdout
  words=[r for r in csv.DictReader(tsv.splitlines(),delimiter=chr(9)) if r.get("level")=="5" and r.get("text","").strip()]
  conf=[]
  for w in words:
   try:
    value=float(w["conf"])
    if value>=0: conf.append(value)
   except (ValueError,KeyError): pass
  text=" ".join(w["text"] for w in words)
  (OCR/f"{label}_page_{i+1:03d}.txt").write_text(text,encoding="utf-8")
  (OCR/f"{label}_page_{i+1:03d}.tsv").write_text(tsv,encoding="utf-8")
  img.unlink(missing_ok=True)
  return {"page_index":i+1,"native_text_file":f"native/{label}_page_{i+1:03d}.txt","ocr_text_file":f"ocr/{label}_page_{i+1:03d}.txt","ocr_tsv_file":f"ocr/{label}_page_{i+1:03d}.tsv","native_chars":len(native_texts[i]),"ocr_chars":len(text),"ocr_word_count":len(words),"ocr_confidence_mean":round(sum(conf)/len(conf),2) if conf else None,"ocr_confidence_min":round(min(conf),2) if conf else None,"ocr_config":{"engine":"tesseract","languages":LANG,"psm":PSM,"dpi":DPI,"render":"pdftoppm grayscale"}}
 workers=max(1,int(os.environ.get("OCR_WORKERS","3")))
 with ThreadPoolExecutor(max_workers=workers) as pool:
  pages=list(pool.map(ocr_one,range(len(reader.pages))))
 (EX/f"{label}_pages.json").write_text(json.dumps(pages,ensure_ascii=False,indent=2),encoding="utf-8")
 return len(pages),sum(p["ocr_confidence_mean"] is None or p["ocr_confidence_mean"]<75 for p in pages)
PDF_COMPARE_PAIRS=[
 ("ND252_GAZETTE_PDF","ND252_SIGNED_PDF"),
 ("ND253_GAZETTE_PDF","ND253_SIGNED_PDF"),
]
def normalize_compare_text(value):
 return " ".join(unicodedata.normalize("NFC",value or "").split())
def compare_pdf_pairs(source_records):
 record_by_name={r["source"]:r for r in source_records}
 outdir=EX/"page_comparisons"; outdir.mkdir(parents=True,exist_ok=True)
 summaries=[]; all_rows=[]
 for left,right in PDF_COMPARE_PAIRS:
  a,b=record_by_name.get(left),record_by_name.get(right)
  pair={"left":left,"right":right,"status":"NOT_COMPARABLE",
        "left_pages":a.get("pages") if a else None,
        "right_pages":b.get("pages") if b else None,
        "page_count_match":None,"pages_compared":0,
        "high_text_similarity_pages":0,"manual_review_required":True,
        "legal_equivalence_conclusion":"NOT_MADE"}
  if not a or not b or a.get("status")!="OK" or b.get("status")!="OK":
   pair["reason"]="One or both source extractions failed."
   summaries.append(pair); continue
  left_pages=int(a.get("pages",0)); right_pages=int(b.get("pages",0))
  pair["page_count_match"]=left_pages==right_pages
  for page in range(1,min(left_pages,right_pages)+1):
   l_ocr=OCR/f"{left}_page_{page:03d}.txt"
   r_ocr=OCR/f"{right}_page_{page:03d}.txt"
   l_native=NATIVE/f"{left}_page_{page:03d}.txt"
   r_native=NATIVE/f"{right}_page_{page:03d}.txt"
   lo=normalize_compare_text(l_ocr.read_text(encoding="utf-8")) if l_ocr.exists() else ""
   ro=normalize_compare_text(r_ocr.read_text(encoding="utf-8")) if r_ocr.exists() else ""
   ln=normalize_compare_text(l_native.read_text(encoding="utf-8")) if l_native.exists() else ""
   rn=normalize_compare_text(r_native.read_text(encoding="utf-8")) if r_native.exists() else ""
   ocr_ratio=difflib.SequenceMatcher(None,lo,ro).ratio() if lo and ro else None
   native_ratio=difflib.SequenceMatcher(None,ln,rn).ratio() if ln and rn else None
   ratio=ocr_ratio if ocr_ratio is not None else native_ratio
   status="TEXT_SIMILARITY_HIGH_REVIEW_REQUIRED" if ratio is not None and ratio>=0.995 else "TEXT_DIFFERENCE_REVIEW_REQUIRED"
   if ratio is None: status="NO_COMPARABLE_TEXT_REVIEW_REQUIRED"
   diff_file=None
   if ratio is not None and ratio<0.995:
    diff_file=f"{left}_vs_{right}_page_{page:03d}.diff.txt"
    diff_lines=difflib.unified_diff(
      (lo or ln).splitlines(),
      (ro or rn).splitlines(),
      fromfile=f"{left}:page:{page}",
      tofile=f"{right}:page:{page}",
      lineterm=""
    )
    (outdir/diff_file).write_text("\\n".join(diff_lines)+"\\n",encoding="utf-8")
   row={"left":left,"right":right,"page":page,
        "left_ocr_chars":len(lo),"right_ocr_chars":len(ro),
        "ocr_similarity":round(ocr_ratio,6) if ocr_ratio is not None else None,
        "left_native_chars":len(ln),"right_native_chars":len(rn),
        "native_similarity":round(native_ratio,6) if native_ratio is not None else None,
        "difference_file":diff_file,
        "status":status,"manual_visual_review_required":True}
   all_rows.append(row)
   pair["pages_compared"]+=1
   if status=="TEXT_SIMILARITY_HIGH_REVIEW_REQUIRED":
    pair["high_text_similarity_pages"]+=1
  if pair["page_count_match"]:
   pair["status"]="TEXT_COMPARISON_COMPLETED_REVIEW_REQUIRED"
  else:
   pair["status"]="PAGE_COUNT_MISMATCH_REVIEW_REQUIRED"
  pair["reason"]="Normalized native/OCR similarity only; not a legal, visual, signature or annex equivalence finding."
  summaries.append(pair)
 fields=["left","right","page","left_ocr_chars","right_ocr_chars","ocr_similarity",
         "left_native_chars","right_native_chars","native_similarity","difference_file","status",
         "manual_visual_review_required"]
 with (outdir/"page_comparison.csv").open("w",encoding="utf-8",newline="") as handle:
  writer=csv.DictWriter(handle,fieldnames=fields); writer.writeheader(); writer.writerows(all_rows)
 (outdir/"pair_summary.json").write_text(json.dumps(summaries,ensure_ascii=False,indent=2),encoding="utf-8")
 lines=["# P0 — So sánh tương đồng văn bản theo trang","",
        "- Điểm số đo tương đồng văn bản OCR/native sau chuẩn hóa Unicode và khoảng trắng.",
        "- Mọi trang đều yêu cầu reviewer xem trực quan.",
        "- Không tự kết luận PASS/ACCEPT hoặc đồng nhất pháp lý từ tỷ lệ tương đồng.","",
        "| Cặp nguồn | Trang A/B | Đã so sánh | Tương đồng cao | Trạng thái |",
        "|---|---:|---:|---:|---|"]
 for item in summaries:
  lines.append(f"| {item['left']} ↔ {item['right']} | {item.get('left_pages')} / {item.get('right_pages')} | {item.get('pages_compared')} | {item.get('high_text_similarity_pages')} | {item['status']} |")
 (outdir/"COMPARISON_REPORT.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
 return summaries

def main():
 manifest={"run_id":RUN_ID,"created_utc":datetime.now(timezone.utc).isoformat(),"tool_versions":{},"ocr_config":{"dpi":DPI,"languages":LANG,"psm":PSM},"sources":[]}
 for cmd in (["python","--version"],["tesseract","--version"],["pdftoppm","-v"]):
  try: manifest["tool_versions"][cmd[0]]=subprocess.run(cmd,check=False,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT).stdout.splitlines()[0]
  except Exception as e: manifest["tool_versions"][cmd[0]]=repr(e)
 for name,url in SOURCES.items():
  rec={"source":name,"url":url,"downloaded_at_utc":datetime.now(timezone.utc).isoformat()}
  try:
   p,digest,ctype,size=download(name,url); rec.update({"status":"OK","local_file":str(p.relative_to(OUT)),"bytes":size,"sha256":digest,"content_type":ctype})
   if name.endswith("_PDF"):
    rec["signature_probe"]=inspect_pdf_signature(p,name)
    count,low=extract_pdf(p,name); rec.update({"pages":count,"low_confidence_pages_lt75":low,"native_text_and_ocr_saved_separately":True})
   else: rec.update(extract_docx(p))
  except Exception as e: rec.update({"status":"FAILED","error":repr(e)})
  manifest["sources"].append(rec)
 manifest["page_comparisons"]=compare_pdf_pairs(manifest["sources"])
 (OUT/"extraction_manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding="utf-8")
 lines=["# P0 — Hồ sơ trích xuất nguồn chính thức","",f"- Run: {RUN_ID}",f"- UTC: {manifest['created_utc']}",f"- OCR: Tesseract {LANG}, PSM {PSM}, {DPI} DPI, grayscale; cùng cấu hình cho cả bốn PDF.","- PDF/DOCX gốc giữ nguyên trong raw_sources; native text, OCR text và TSV/confidence lưu riêng.","- DOCX ZIP path chỉ chuẩn hóa trên bản sao trích xuất; không ghi đè tệp nguồn.","","| Nguồn | Trạng thái | Trang/khối nội dung | SHA-256 |","|---|---|---:|---|"]
 for r in manifest["sources"]: lines.append(f"| {r['source']} | {r['status']} | {r.get('pages',r.get('body_blocks','—'))} | {r.get('sha256','—')} |")
 (OUT/"P0_REPORT.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
 print(json.dumps({"run_id":RUN_ID,"output":str(OUT),"sources":[{k:v for k,v in r.items() if k in ("source","status","pages","body_blocks","paragraphs","table_rows","footnotes","endnotes","low_confidence_pages_lt75","sha256","error")} for r in manifest["sources"]]},ensure_ascii=False))
 failed=[r for r in manifest["sources"] if r["status"]!="OK"]
 if failed: raise SystemExit(f"{len(failed)} source extraction(s) failed; inspect extraction_manifest.json")
if __name__=="__main__": main()
