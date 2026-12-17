import json,glob,os
sheets={os.path.basename(p)[:-5]:json.load(open(p)) for p in glob.glob('sheets/*.json')}
for n,rows in sheets.items():
    for r in rows:
        for k,v in r.items():
            if v is None and not (n=="rooms" and k=="key_item") and not (n=="items" and k=="opens"):
                print(f"UNFILLED {n}.{r['id']}.{k}")
            if v is False and k=="verified": print(f"UNVERIFIED {n}.{r['id']}")
ids={r['id'] for r in sheets['items']}; rooms={r['id'] for r in sheets['rooms']}
for r in sheets['rooms']:
    if r['key_item'] and r['key_item'] not in ids: print("BROKEN ref rooms",r['id'],r['key_item'])
for r in sheets['items']:
    if r['spawn_room'] not in rooms: print("BROKEN ref items.spawn_room",r['id'])
    if r['opens'] and r['opens'] not in rooms: print("BROKEN ref items.opens",r['id'])
