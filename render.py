from html import escape

PHI_BANNER = (
    "Demo only. Do not enter PHI or real patient data: no real names, MRNs, "
    "dates of birth or clinical details. Entries are kept in this browser session only."
)


def issue_card_html(issue, css_class, flags=""):
    e = lambda key: escape(str(issue[key]))
    return f"""
<div class="rx-card {css_class}">
  <div style="display:flex;justify-content:space-between;align-items:center;">
    <span style="font-family:\'IBM Plex Mono\',monospace;font-size:0.8rem;color:#8b949e;">{e('ts')} · {e('mrn')} · {e('unit')} {e('bed')}</span>
    <span class="tag">{e('priority')}</span>
  </div>
  <div style="font-weight:600;margin:6px 0 4px;">{e('name')}</div>
  <div style="font-size:0.88rem;color:#c9d1d9;margin-bottom:8px;">{e('summary')}</div>
  <span class="tag">{e('category')}</span>
  {flags}
</div>
"""


def note_card_html(note):
    e = lambda key: escape(str(note[key]))
    return f"""
<div class="rx-card stable">
  <div style="font-family:\'IBM Plex Mono\',monospace;font-size:0.75rem;color:#8b949e;">{e('ts')} · {e('author')}</div>
  <div style="margin-top:6px;font-size:0.9rem;">{e('note')}</div>
</div>
"""
