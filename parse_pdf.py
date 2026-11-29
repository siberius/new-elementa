import fitz
import re
import json

doc = fitz.open('vyroci.pdf')

def get_col(x):
    if x < 155: return 0 # Datum
    if x < 255: return 1 # Typ
    if x < 355: return 2 # Prvek / Částice
    if x < 452: return 3 # Událost / Osobnost (Rok)
    return 4 # Zajímavost a souvislosti

def clean_text(text):
    # Fix broken hyphenation e.g. "nepostradateln ý" -> "nepostradatelný"
    text = re.sub(r'(\w+)\s+([ýáíéúůóě])', r'\1\2', text)
    # Remove footnote references: word followed by footnote digit: e.g. "radium1;" -> "radium;", "Německa3" -> "Německa"
    text = re.sub(r'([a-zA-Zá-žÁ-Ž]{2,})\d{1,3}([,;.\s]|$)', r'\1\2', text)
    text = re.sub(r'([a-zA-Zá-žÁ-Ž]{2,})\d{1,3}([,;.\s]|$)', r'\1\2', text)
    # Remove URL fragments or reference leftovers if any slipped in
    text = re.sub(r'https?://\S+', '', text)
    # Normalize whitespaces
    text = re.sub(r'\s+', ' ', text).strip()
    return text

month_headers = ['Leden', 'Únor', 'Březen', 'Duben', 'Květen', 'Červen', 
                 'Červenec', 'Srpen', 'Září', 'Říjen', 'Listopad', 'Prosinec']

entries = {}
current_key = None

for p_idx in range(104):
    page = doc[p_idx]
    words = page.get_text('words')
    
    # Filter header on page 0
    if p_idx == 0:
        words = [w for w in words if w[1] > 380]
    
    # Filter out table header words on any page
    # Also filter out month titles like "Únor (29 dní)", "Březen (31 dní)"
    filtered_words = []
    for w in words:
        txt = w[4]
        # Ignore table headers
        if txt in ['Datum', 'Typ', 'Událost', 'Zajímavost', 'souvislosti', '(Rok)'] and w[1] < 120:
            continue
        if txt in ['Prvek', 'Částice', '/'] and w[1] < 120 and (w[0] < 160 or w[0] > 240):
            continue
        # Ignore month banners e.g. "Únor", "(29", "dní)"
        if any(txt.startswith(m) for m in month_headers) and w[1] < 120:
            continue
        if re.match(r'^\(\d+', txt) and w[1] < 120:
            continue
        if txt == 'dní)' and w[1] < 120:
            continue
        filtered_words.append(w)
        
    words = filtered_words
    
    # Identify date anchors on this page (col 0: x < 155)
    # Date format: D. M.
    date_words = [w for w in words if w[0] < 155 and re.match(r'^\d+\.$', w[4])]
    date_words.sort(key=lambda w: (w[1], w[0]))
    
    dates_on_page = []
    i = 0
    while i < len(date_words):
        w1 = date_words[i]
        d_val = int(w1[4].rstrip('.'))
        if i + 1 < len(date_words) and abs(date_words[i+1][1] - w1[1]) < 25:
            w2 = date_words[i+1]
            m_val = int(w2[4].rstrip('.'))
            dates_on_page.append({'day': d_val, 'month': m_val, 'y': min(w1[1], w2[1])})
            i += 2
        else:
            i += 1
            
    # Sort words by y, then x
    words.sort(key=lambda w: (w[1], w[0]))
    
    for w in words:
        y = w[1]
        x = w[0]
        # Find which date this word belongs to
        matching_date = None
        for d in dates_on_page:
            if y >= d['y'] - 6:
                matching_date = d
            else:
                break
                
        if matching_date is not None:
            key = f"{matching_date['month']:02d}-{matching_date['day']:02d}"
            if key != current_key:
                current_key = key
                if current_key not in entries:
                    entries[current_key] = {
                        'day': matching_date['day'],
                        'month': matching_date['month'],
                        'cols': {0: [], 1: [], 2: [], 3: [], 4: []}
                    }
        
        if current_key is not None:
            col = get_col(x)
            entries[current_key]['cols'][col].append(w)

print(f"Total entries parsed: {len(entries)}")

# Check 02-29 and 12-31 again
for k in ['02-29', '12-31']:
    e = entries[k]
    typ = ' '.join(w[4] for w in e['cols'][1])
    prvek = ' '.join(w[4] for w in e['cols'][2])
    kdo = ' '.join(w[4] for w in e['cols'][3])
    txt = ' '.join(w[4] for w in e['cols'][4])
    print(f"[{k}] Typ: {clean_text(typ)} | Prvek: {clean_text(prvek)}")
    print(f"     Kdo: {clean_text(kdo)}")
    print(f"     Txt: {clean_text(txt)}")
