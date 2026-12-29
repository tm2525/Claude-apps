"""One-off: turn the old deck (102 cards) into cards.json, and add picture and guideline cards."""
import json
old=json.load(open('/tmp/cards.json'))
CCS='ESC chronic coronary syndromes guideline 2024';ACS='ACC/AHA acute coronary syndromes guideline 2025';VHD='ESC/EACTS valve guideline 2025';HF='ESC heart failure guideline 2026';CKD='ESC heart and kidney disease guideline 2026';NCS='AHA/ACC non-cardiac surgery guideline 2026';K='Kern, Cardiac Catheterization Handbook, 5th ed, 2011'
AP={'views':'views','anatomy':'anatomy','grading':'grading','decision':'decision','pitfalls':'pitfalls'}
EP={'Rate':'ecgbasic','Intervals':'ecgbasic','Axis':'ecgbasic','Hypertrophy':'ecgbasic','Conduction':'rhythm','Rhythm':'rhythm','Monitor':'rhythm','STEMI':'mi','Metabolic':'ecgother','Pericardium':'ecgother','Other':'ecgother','Post-op':'postop'}
FIX={'Thresholds for a significant stenosis by eye and by physiology?':('By eye: 70% or more, or 50% or more in the left main.\nIntermediate lesions need a test: 40 to 90% outside the left main, 40 to 70% in it.\n- **FFR** 0.80 or less\n- **iFR** 0.89 or less\n- **QFR** 0.80 or less\n- **Left main IVUS** lumen area below 6 mm²',CCS),
'Coronary disease found at pre-valve work-up: when to graft?':('CABG at the time of valve surgery is recommended for stenosis of 70% or more, and should be considered for 50 to 70%.',VHD)}
# question start -> (angio section, drawing set)
F={'Which projection is the':('views','views',[2]),'Best views for the mid':('views','views',[3,5]),'Best view for proximal and mid RCA':('views','views',[6,7,8]),'How do you tell LAO':('views','views',[5,3]),'What is the "box':('views','box4',None),'Which walls do you see':('lvgram','lvg',None),'Which views show a vein':('postcabg','gview',None),
'Define coronary dominance':('anatomy','dom',None),'Which coronary anomaly':('anatomy','anom',[1]),'Anomalous circumflex':('anatomy','anom',[2]),'Left main from the right sinus':('anatomy','eye',[3]),'What does a posterior dot':('anatomy','eye',[2]),'An "eye" in RAO':('anatomy','eye',[0,1]),'What is the usual order of vein':('postcabg','gview',None),
'TIMI flow grades':('flow','timi',None),'Rentrop':('flow','ren',None),'Medina 1,0,1':('medina','med',[1]),'J-CTO':('postcabg','jcto',None),'What makes a lesion':('stenosis','shape',None),'FFR: how':('significance','ffr',None),'Angiographic mitral':('lvgram','mrg',None),'Angiographic aortic':('lvgram','arg',None),
'What is the LIMA string':('postcabg','comp',None),'Does FFR guidance':('significance','comp',None),'A proximal RCA looks':('pressure','pit',[2]),'Mid LAD narrows':('pitfalls','pit',[4,5]),'Why can a single':('pitfalls','ecc',None),'Pressure ventricularises':('pressure','press',None),'Long left main with':('pitfalls','miss',[2]),'No circumflex is seen':('pitfalls','miss',[0]),'Why does hypotension':('pressure','lmperf',None),
'Contrast persists':('culprit','feat',[4]),'Inferior STEMI with':('ecg','ecg',[4]),'Horizontal ST':('ecg','ecg',[6]),'ST depression in ≥6':('ecg','ecg',[7])}
SEC={'views':'views','anatomy':'anatomy','grading':'stenosis','decision':'summary','pitfalls':'pitfalls'}
TAG={'views':'technique','anatomy':'anatomy','grading':'classification','decision':'decision','pitfalls':'pitfall'}
C=[];order=[]
import hashlib
cid=lambda q:hashlib.sha1(q.encode()).hexdigest()[:10]
def add(page,sec,q,a,src,tag,anchor,fig=None,ix=None,cap=True):
    C.append(dict(id=cid(q+('' if cap else '|'+str(fig)+str(ix))),page=page,sec=sec,q=q,a=a,src=src,tag=tag,anchor=anchor,fig=[fig,ix] if fig else None))
for g,q,a in old:
    order.append(cid(q));src=''
    if q in FIX:a,src=FIX[q]
    k=next((v for s,v in F.items() if q.startswith(s)),None)
    if g.startswith('Angiogram, '):
        s=g[11:];add(AP[s],s.capitalize(),q,a,src or 'Angiogram Reading System',TAG[s],k[0] if k else SEC[s],*(k[1:] if k else ()))
    else:add(EP[g],g,q,a,src or 'Lead II and Angiogram Reading System',{'STEMI':'classification','Post-op':'decision'}.get(g,'ECG'),'ecg',*(k[1:] if k else ()))
# guidelines
def G(sec,q,a,src,anchor='updates',fig=None,ix=None):add('guide',sec,q,a,src,'guideline',anchor,fig,ix)
G('Doing the angiogram','Which arterial access does ESC 2024 prefer for coronary angiography?','Radial (class I, level A).',CCS)
G('Doing the angiogram','ESC 2024: how should an intermediate stenosis outside the left main be assessed before treating it?','With FFR or iFR (class I, level A), or QFR (class I, level B). It counts 40 to 90% by eye as intermediate.',CCS,'significance','ffr')
G('Doing the angiogram','ESC 2024: what should be considered for an intermediate left main stenosis?','FFR or iFR (IIa, level A), or IVUS (IIa, level B), before revascularisation. Intermediate here is 40 to 70% by eye.',CCS,'significance')
G('Doing the angiogram','Should every coronary be pressure-wired as a routine?','No. ESC 2024 advises against systematic wiring of all vessels (class III). Test the intermediate lesions.',CCS,'significance')
G('Doing the angiogram','When is IVUS or OCT recommended to guide PCI?','For anatomically complex lesions: left main, true bifurcations and long lesions (ESC 2024, class I). The ACC/AHA 2025 guideline makes it class 1 for complex lesions in ACS.',CCS+'; '+ACS)
G('Doing the angiogram','Angina, but no obstructive disease on the angiogram. What next?','Invasive coronary function testing, if symptoms persist despite treatment (class I). It looks for spasm with acetylcholine and for small vessel disease with CFR and IMR.',CCS)
G('Doing the angiogram','eGFR below 30 and an angiogram is needed. What does ESC 2026 advise?','Use low or iso-osmolar contrast with contrast-sparing technique (class I). IV hydration around the procedure may be considered (IIb). Do not withhold a needed angiogram because of the kidneys.',CKD)
G('Acute coronary syndromes','Multivessel disease in STEMI or NSTE-ACS: treat only the culprit?','No. ACC/AHA 2025 recommends complete revascularisation in both (class 1). PCI or CABG depends on how complex the disease is and on comorbidity.',ACS)
G('Acute coronary syndromes','NSTE-ACS at intermediate or high risk: when should angiography happen?','During the same admission, with the intention to revascularise. Unstable patients go sooner.',ACS)
G('Before surgery','When can CT replace an invasive angiogram before valve surgery?','When the likelihood of obstructive coronary disease is low or moderate, 50% or less. A good-quality scan can rule it out.',VHD)
G('Before surgery','Why be careful with FFR in severe aortic stenosis?','The valve lesion changes coronary flow, so the usual cut-offs are not well established.',VHD,'significance')
G('Before surgery','Coronary disease before TAVI: when is PCI considered?','PCI should be considered for 90% or tighter in a vessel of at least 2.5 mm. From 70% it may be considered, depending on symptoms.',VHD)
G('Before surgery','Heart failure: when is invasive coronary angiography recommended?','With angina and a high probability of obstructive disease, if the patient could have revascularisation (class I). In HFrEF with a high likelihood of disease it should be considered (IIa).',HF)
G('Before surgery','Left main stenosis found before elective non-cardiac surgery. What does AHA/ACC 2026 say?','Revascularising first and deferring the operation is reasonable if the left main stenosis is significant, 50% or more (class 2a). Routine revascularisation before non-cardiac surgery is not recommended without left main disease.',NCS)
# pictures: the drawing is the question
fg=json.load(open('figs.json'))
def P(page,sec,q,k,ixs,anchor,src='Angiogram Reading System',lead=True):
    for i in ixs:
        n,c=fg[k][i][1].rstrip('.'),fg[k][i][2];rest=c[len(fg[k][i][1]):].strip()
        add(page,sec,q,('**'+n+'**\n'+rest).strip(),src,'picture',anchor,k,[i],False)
P('views','Name the view','Which view is this?','views',range(9),'views')
P('anatomy','Dominance','Which dominance pattern is this? RCA in red, circumflex in amber.','dom',range(3),'anatomy')
P('anatomy','Abnormal origins','Seen from below. What is abnormal?','anom',[1,2,3],'anatomy')
P('anatomy','Abnormal origins','RAO view, left main from the right sinus (left main black, LAD teal, circumflex amber). Which course, and is it dangerous?','eye',range(4),'anatomy',K)
P('grading','Stenosis','Estimate the diameter stenosis.','sten',[1,2,3],'stenosis')
P('grading','Flow','What TIMI flow grade is this?','timi',range(4),'flow')
P('grading','Flow','What Rentrop collateral grade is this?','ren',range(4),'flow')
P('grading','Bifurcation','Give the Medina class. Is it a true bifurcation lesion?','med',range(7),'medina')
P('grading','LV gram','How is the wall at the apex moving? Dashed line is end-diastole.','wm',range(4),'lvgram',K)
P('grading','LV gram','Grade the mitral regurgitation.','mrg',range(4),'lvgram',K)
P('grading','Root shot','Grade the aortic regurgitation.','arg',range(4),'lvgram',K)
P('pitfalls','Culprit signs','Which culprit feature is this?','feat',range(5),'culprit')
P('pitfalls','Culprit signs','Is this occlusion acute or chronic?','occl',range(2),'culprit')
P('pitfalls','Culprit signs','Which angiographic type of SCAD is this?','scad',[0,1],'culprit')
P('pitfalls','Traps','What does this pressure trace at the catheter tip show?','press',range(3),'pressure',K)
P('pitfalls','Traps','A catheter tip and a narrowing. What is going on?','pit',[2,3],'pitfalls')
P('pitfalls','Traps','A vessel seems to be missing (dashed). What else could explain it?','miss',[0,1,2],'pitfalls',K)
P('mi','Name the territory','ST elevation in orange, ST depression in blue. What is the pattern, and which artery do you look at first?','ecg',range(8),'ecg')
ids=[c['id'] for c in C];assert len(ids)==len(set(ids)),'dup ids';assert all(i in ids for i in order)
used={c['fig'][0] for c in C if c['fig']};json.dump({'old_order':order,'cards':C},open('cards.json','w'),ensure_ascii=False,indent=1)
json.dump({k:v for k,v in fg.items() if k in used},open('figs.json','w'),ensure_ascii=False)
from collections import Counter;print(len(C),Counter(c['page'] for c in C),Counter(c['tag'] for c in C))
