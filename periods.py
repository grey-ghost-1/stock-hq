from datetime import date, timedelta

def ttm(rows):
    selected=rows[:4]
    if len(selected)!=4:return None
    for newer,older in zip(selected,selected[1:]):
        if date.fromisoformat(newer['start'])-date.fromisoformat(older['end'])!=timedelta(days=1):return None
    days=(date.fromisoformat(selected[0]['end'])-date.fromisoformat(selected[-1]['start'])).days+1
    return sum(r['val'] for r in selected) if 330<=days<=400 else None


