import sys
DEF=open(sys.argv[1]).read() if len(sys.argv)>1 and sys.argv[1]!='-' else '[]'
BASE=sys.argv[2] if len(sys.argv)>2 else 'https://jowltv.github.io/roteiroccxp26/'
OUT=sys.argv[3] if len(sys.argv)>3 else 'out/index.html'
GC=sys.argv[4] if len(sys.argv)>4 else ''
import json,base64
pts=json.load(open('fonte/pts.json'))
img=base64.b64encode(open('fonte/mapa.jpg','rb').read()).decode()
N={1:"Entrada de convidados",2:"Entrada e saída do público geral",3:"Entrada preferencial",4:"Estacionamento",5:"Transfer do metrô",
6:"Arena de Combates Medievais",7:"Camarins Cosplay / CosHelp",8:"Camarote Omelete",9:"Dimensão RPG",10:"Épico Matrimônio",11:"Excalibur by Universidade Cruzeiro do Sul",12:"Palco Magic",13:"Palco Universe by Universidade Cruzeiro do Sul",
14:"Arena Vingadores: Doutor Destino",15:"Batman, a Exposição",16:"The Lord of the Rings",17:"One Piece Grand Showcase by Toei Animation",
18:"3 Corações e Harry Potter",19:"ADV Tattoo",20:"Albany",21:"BB | Visa",22:"Capcom",23:"CCG",24:"Ciberland",25:"Cup Noodles",26:"Dan Da Dan",27:"Epic Patties Gotham City",28:"Fanta",29:"Funko",30:"Honda e Kuromi",31:"Instituto Ayrton Senna na Corrida pela Educação",32:"Iron Studios",33:"JBL",34:"Jeep",35:"KFC",36:"LEGO®",37:"Mentos",38:"Nintendo",39:"Pokémon GO",40:"Prefeitura de São Paulo",41:"Pringles",42:"Rádio Disney | Rádio TMC",43:"Red Bull",44:"Redragon",45:"Sato Company",46:"Seara",47:"Sebrae",48:"SESI - Custo Brasil",49:"SOS Mata Atlântica",50:"SP Invisível",51:"Tuzzycards",52:"Zona de Descanso T-Zombi da Audible",
53:"Amazon Prime",54:"Chiaroscuro Studios",55:"Crunchyroll",56:"Free Fire",57:"Harry Potter e a Pedra Filosofal | HBO Max",58:"Paramount+",59:"Pokémon - Qual é o seu favorito? Experience",60:"Warner Bros Pictures",
61:"Aleph",62:"Big Head",63:"Blokees",64:"Dark Lab",65:"Epoch | Sylvanian Families",66:"Fandom Box",67:"Geekiosque",68:"Grok Games",69:"Hasbro",70:"Heineken 0.0",71:"Hello Kitty and Friends | Stories We Share",72:"Jambô Editora",73:"JBC - Mangá é Nossa Língua!",74:"Krispy Kreme",75:"Loja Batman",76:"Loja Harry Potter",77:"Loja Senhor dos Anéis",78:"Marvel Store",79:"Mundo dos Colecionáveis",80:"Panini",81:"Piovesan Colecionáveis",82:"Piticas",83:"Rovani Pops",84:"Shein",85:"Shopee",86:"The Blind Box",87:"Topps",88:"Zona Criativa"}
def cat(n): return 'ace' if n<=5 else 'are' if n<=13 else 'exp' if n<=17 else 'mar' if n<=52 else 'est' if n<=60 else 'loj'
items=[{"n":n,"t":N[n],"c":cat(n),"p":pts[str(n)]} for n in range(1,89)]
W,H=3234,947
ESP=[(101,"Artists' Valley",[(1568,570)]),(102,"CCXP Store",[(1997,570)]),(103,"CCXPlay by Red Bull",[(777,430)]),(104,"Cosplay Universe",[(503,443)]),(105,"Fotos & Autógrafos by Heineken 0.0",[(2368,257)]),(106,"Fotos & Autógrafos Creators & Universe",[(740,362)]),(107,"Guilda CCXP — ponto de encontro e trocas",[(256,433)]),(108,"Lounge Creators",[(697,312)]),(109,"Magic Market",[(382,385)]),(110,"Palco Blast! by Seara",[(2512,256)]),(111,"Palco Omelete by BB | Visa",[(2504,480)]),(112,"Palco Omni",[(370,508)]),(113,"Palco Thunder",[(2756,327)])]
items+=json.load(open('fonte/srv.json'))
items+= [{"n":n,"t":t,"c":"esp","p":[[x/W,y/H] for x,y in p]} for n,t,p in ESP]
det=json.load(open('fonte/det.json'))
K={"PALCO THUNDER":113,"PALCO OMELETE":111,"PALCO BLAST!":110,"PALCO UNIVERSE":13,"PALCO MAGIC":12,"PALCO OMNI":112,"DIMENSÃO RPG":9,"PALCO CHIAROSCURO":54,"FOTOS & AUTÓGRAFOS":105,"FOTOS & AUTÓGRAFOS - CREATORS & UNIVERSE":106,"ARTISTS' VALLEY - AUTÓGRAFOS":101}
P=[]
for u,d,h,e,t,l,pr,gu,ci in det['R']:
  P.append([d,h,t,K[l.upper()],e,pr,gu,ci,u])
P.sort(key=lambda x:(x[0],x[1]))
h=open('fonte/tpl.html').read().replace('__IMG__',img).replace('__DATA__',json.dumps(items,ensure_ascii=False)).replace('__PROG__',json.dumps(P,ensure_ascii=False)).replace('__GC__',json.dumps(GC)).replace('__DEF__',DEF).replace('__BASE__',json.dumps(BASE)).replace('__OLDA__',open('fonte/olda.json').read()).replace('__AT__',open('fonte/ativ.json').read()).replace('__CS__',json.dumps(det['cs'],ensure_ascii=False))
open(OUT,'w').write(h)
