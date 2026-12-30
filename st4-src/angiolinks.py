"""Links from note sections to the angiogram app (../angio/) and the viva cases (../angiocards/#viva).
Runs on the built sections, so the notes themselves stay untouched. The angiogram app holds the links back."""
A = '../angio/#'
V = ('../angiocards/#viva', 'Viva cases with angiograms')
R = 'c5--reading-a-coronary-angiogram-part-'
LINKS = {
    R + '1-which-view-which-vessel': [(A + 'views', 'Turn the coronary tree to any view'), (A + 'anatomy', 'Segments')],
    R + '2-the-right-coronary-dominance-gradi': [(A + 'stenosis', 'Stenosis drawings'), (A + 'medina', 'Medina')],
    R + '3-flow-collaterals-and-grafts': [(A + 'flow', 'TIMI and collaterals'), (A + 'postcabg', 'Graft angiograms')],
    R + '4-the-surgeon-s-read-physiology-and-': [(A + 'significance', 'Which lesions matter'), (A + 'grafts', 'Planning the grafts'), V],
    'c5--viva-case-stable-ischaemic-heart-disease-and-cabg-tsra-clinical-scenar': [V],
    'c5--viva-case-acute-myocardial-infarction-and-unstable-angina-tsra-clinica': [V, (A + 'culprit', 'Finding the culprit')],
    'c5--viva-case-post-infarction-ventricular-septal-defect-tsra-clinical-scen': [V],
    'c5--2024-esc-chronic-coronary-syndromes-guideline-part-2-invasive-angiogra': [(A + 'updates', 'Guideline summary')],
    'c5--esc-2023-acute-coronary-syndromes-guideline-cabg-and-mechanical-compli': [(A + 'culprit', 'Finding the culprit'), V],
    'c10--2025-esc-eacts-vhd-guidelines-coronary-disease-af-and-associated-condi': [(A + 'updates', 'Guideline summary')],
    'c13--reading-the-ecg-and-the-rhythm-strip-after-cardiac-surgery-part-1-a-fi': [(A + 'territory', 'Which leads, which wall, which artery'), (A + 'ecg', 'ECG reader')],
    'c13--reading-the-ecg-and-the-rhythm-strip-after-cardiac-surgery-part-2-af-f': [(A + 'ecg', 'ECG reader')],
    'c13--reading-the-ecg-and-the-rhythm-strip-after-cardiac-surgery-part-3-the-': [(A + 'ecg', 'ECG reader')],
    'c13--reading-the-ecg-and-the-rhythm-strip-after-cardiac-surgery-part-4-pota': [(A + 'ecg', 'ECG reader')],
    'c17--perioperative-myocardial-infarction-after-cardiac-surgery-causes-diagn': [(A + 'postcabg', 'Graft angiograms'), V],
    'c17--fifth-universal-definition-of-mi-2026-read-in-full-part-2-ecg-criteria': [(A + 'territory', 'Which leads, which wall, which artery'), (A + 'ecg', 'ECG reader')],
    'fc1--2-coronary-anatomy-and-dominance': [(A + 'territory', 'Artery, wall and ECG leads together'), (A + 'anatomy', 'Coronary anatomy drawings')],
    'fc1--3-grading-stenosis-severity': [(A + 'stenosis', 'Stenosis drawings')],
    'fc1--5-syntax-score': [(A + 'syntax', 'SYNTAX')],
    'fc1--8-ffr-thresholds-and-recommendations': [(A + 'significance', 'Which lesions matter')],
    'g12--anomalous-aortic-origin-of-a-coronary-artery-aats-2017-recommendations': [(A + 'anatomy', 'Abnormal origins, drawn'), V],
    'g12--coronary-artery-anomalies': [(A + 'anatomy', 'Abnormal origins, drawn')],
    'fc1--6-complications': [(A + 'trouble', 'When PCI goes wrong, drawn'), V],
    'fc1--14-intracoronary-imaging-ivus-and-oct': [(A + 'inside', 'IVUS and OCT drawings, and the 2026 trials')],
    'fc1--12-microvascular-disease-anoca-inoca': [(A + 'anoca', 'Clear arteries, drawn')],
    'c11--viva-case-redo-coronary-artery-bypass-tsra-clinical-scenarios-ch-37': [(A + 'redo', 'Redo CABG or PCI'), (A + 'ct', 'CT behind the sternum'), V],
    'c5--esc-2024-guideline-subclavian-artery-stenosis-and-the-internal-mammary': [(A + 'unusual', 'Steal, drawn'), V],
    'g3--american-achd-guideline-2025-coronary-anomalies-coronary-fistula-and-v': [(A + 'unusual', 'Fistula and ALCAPA, drawn')],
    'g12--kawasaki-disease-coronary-bypass-in-children': [(A + 'unusual', 'Aneurysms, drawn'), V],
    'c5--coronary-surgery-evidence-2025-to-2026-newton-cabg-favor-iv-qvas-two-s': [(A + 'evidence', 'Trials to have ready')],
    'k27--coronary-angiogram-what-to-look-for-in-two-minutes': [(A + 'passes', 'The reading order'), V],
}


def add(secs):
    for hid, ls in LINKS.items():
        mark = f'<h2 id="{hid}">'
        assert secs.count(mark) == 1, ('section renamed or gone', hid)
        i = secs.index('<div class="secb">', secs.index(mark)) + len('<div class="secb">')
        assert i - secs.index(mark) < 600, hid
        h = ' · '.join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for u, t in ls)
        secs = secs[:i] + f'<p class="applinks"><strong>In the angiogram app:</strong> {h}</p>' + secs[i:]
    return secs
