import json; json.dump({n: json.load(open(f'voix/{n}.json')) for n in ['h1','h2','h3','h4','h5','h6','h7','h8','h9','h0']}, open('pistes.json','w'))
