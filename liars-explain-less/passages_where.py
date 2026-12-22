import re,json
from collections import OrderedDict
def norm_lines(p): return open(p,errors='ignore').read().split('\n')
R=OrderedDict() # code: (who, subject, file, l0, l1, label regex, keyword regex, words)
def put(k,who,subj,f,l0,l1,label,kw,n=2000): R[k]=(who,subj,f,l0,l1,label,kw,n)
SG='being taken as a prisoner to see the opened graves in the forest'
put('R1a','Lt. Col. Stewart',SG,'h01.txt',243,None,r'Colonel Stewart\.',r'grave|bodies|boots|uniform|forest|dug|letters|photograph|plane|train')
put('R1b','Col. Van Vliet',SG,'hall.txt',2347,5230,r'Colonel Van Vliet\.',r'grave|bodies|boots|uniform|forest|dug|letters|photograph|plane|train')
SC='the visit of the group of foreign doctors to the opened graves'
kwc=r'grave|bodies|autops|post.?mortem|skull|protocol|forest|professor|plane|letters|cuts|Markov'
put('R2a','Dr. Tramsen',SC,'h05.txt',12811,14678,r'Dr\. Tramsen\.',kwc)
put('R2b','Dr. Naville',SC,'h05.txt',22691,23479,r'Dr\. Naville\.',kwc)
put('R3a','Dr. Orsos',SC,'h05.txt',22293,22691,r'Dr\. Ors',kwc)
put('R3b','Dr. Palmieri',SC,'h05.txt',23479,None,r'Dr\. Palmieri\.',kwc)
SP='the first flight of a Polish group to the graves in the forest'
put('R4a','Mr. Goetel',SP,'h04.txt',15747,16566,r'Goetel\.',r'grave|bodies|plane|flew|forest|letters|loudspeaker|delegation|Smolensk')
put('R4b','Mr. Kawecki',SP,'h05.txt',16362,16978,r'Kawecki\.',r'grave|bodies|plane|flew|forest|letters|delegation|Smolensk|Goetel')
SH='the country house in the forest where the regimental staff lived, and the graves'
kwh=r'castle|house|grave|cross|bones|wolf|forest|staff|cook|shots|servants|women|Poles'
put('R5a','Col. Bedenk',SH,'h05.txt',2070,2700,r'Bedenk\.',kwh)
put('R5b','Col. Ahrens',SH,'h05.txt',4990,6114,r'Ahrens\.',kwh)
put('R6a','Lt. von Eichborn',SH,'h05.txt',4557,6114,r'Eichborn\.',kwh)
put('R6b','Gen. Oberhaeuser',SH,'h05.txt',3165,4557,r'Ober?h\w*\.',kwh)
ST='life in the prisoner camp and how the prisoners were taken away in groups'
kwt=r'camp|transport|groups?|list|train|searched|rumou?r|commissar|monastery|guards|left|trucks|bread'
put('R7a','Mr. Mlynarski',ST,'h03.txt',7052,8445,r'Mlynarski\.',kwt)
put('R7b','Mr. Czapski',ST,'h05.txt',567,1773,r'Czapski\.',kwt)
put('R8a','Mr. Furtek',ST,'h04.txt',628,1578,r'Furtek\.',kwt)
put('R8b','Witness B',ST,'h04.txt',4749,5422,r'Mr\. B\.',kwt)
SX='guarding and digging up the graves in the forest'
kwx=r'grave|bodies|guard|dug|exhum|Voss|visitors|forest|delegation|wolf|witness'
put('R9a','Mr. Pfeiffer',SX,'h05.txt',7178,7815,r'Pfeiffer\.',kwx)
put('R9b','Mr. Vogelpoth',SX,'h05.txt',7815,8167,r'Vogelpoth\.',kwx)
put('R10a','Col. Grobicki',ST,'hall.txt',13371,15705,r'Grobicki\.',kwt)
put('R10b','Mr. Felsztyn',ST,'h04.txt',6437,6791,r'Felsztyn\.',kwt)
put('F1a','Pyatakov','the flight abroad to see the exiled leader','m37.txt',4038,6632,r'^\s*Pyatakov:',r'Oslo|aerodrome|airplane|aeroplane|passport|Bukhartsev|Gustav|Tiergarten|Norway|villa')
put('F1b','Bukhartsev','the flight abroad to see the exiled leader','m37.txt',5500,6651,r'^\s*Bukhartsev:',r'Oslo|aerodrome|airplane|aeroplane|passport|Gustav|Stirner|Tiergarten|Bukhartsev')
put('F2a','Radek','the letters carried between him and the exiled leader','m37.txt',6651,13820,r'^\s*Radek:',r'Romm|letter|book|novel|burn|Trotsky')
put('F2b','Romm','the letters carried to and from the exiled leader','m37.txt',10889,13820,r'^\s*Romm:',r'Radek|letter|book|novel|Bois|Sedov|Paris')
put('F3a','Shestov','the staged car accident and other attacks in the mining district','m37.txt',17000,22100,r'^\s*Shestov:',r'Arnold|Molotov|accident|gully|ditch|Cherepukhin|Ordjonikidze|Orjonikidze')
put('F3b','Arnold','the staged car accident and other attacks in the mining district','m37.txt',22800,25300,r'^\s*Arnold:',r'car|Molotov|accident|gully|ditch|Shestov|Cherepukhin|garage|Orjonikidze')
put('F4a','Drobnis','sabotage at the chemical works and the mine explosion','m37.txt',15800,17025,r'^\s*Drobnis:',r'Kemerovo|mine|explosion|gas|Norkin|Tsentralnaya|works|Noskov')
put('F4b','Norkin','sabotage at the chemical works','m37.txt',21500,22860,r'^\s*Norkin:',r'Kemerovo|works|explosion|power|Drobnis|Pyatakov|furnace|coal')
put('F5a','Knyazev','train wrecks arranged for a foreign secret service','m37.txt',27193,29500,r'^\s*(Kn|Ky)yazev:',r'wreck|train|Japanese|station|Turok|money|killed|Livshitz')
put('F5b','Turok','train wrecks arranged for a foreign secret service','m37.txt',28800,30600,r'^\s*Turok:',r'wreck|train|Japanese|station|Kn?yazev|money|killed|roubles')
put('F6a','Hrasche','secret papers for a foreign agent, and accidents at the chemical works','m37.txt',31400,33000,r'^\s*Hrasche:',r'agent|German|Lenz|Meyerowitz|secret|Rataichak|Pushin|papers')
put('F6b','Pushin','secret papers for a foreign agent, and accidents at the chemical works','m37.txt',31600,33760,r'^\s*Pushin:',r'agent|German|Lenz|secret|Rataichak|Hrasche|explosion|Gorlovka')
put('F7a','Bulanov','poisoning the new minister in his office','m38.txt',20459,60000,r'^\s*Bulanov:',r'poison|mercury|spray|carpet|curtain|Yezhov|office|acid|Savolainen')
put('F7b','Yagoda','the killing of his chief and others by doctors and by poison','m38.txt',20459,60000,r'^\s*Yagoda:',r'poison|Menzhinsky|Gorky|Kryuchkov|Levin|Yezhov|Kazakov|Yenukidze|Peshkov')
put('F8a','Kazakov','the medical treatment that killed the head of the secret police','m38.txt',20459,60000,r'^\s*(Dr\. )?Kazakov:',r'Menzhinsky|Yagoda|Levin|lysates|car|office|paint|smell|heart')
put('F8b','Levin','the medical treatment that killed the head of the secret police','m38.txt',20459,60000,r'^\s*(Dr\. )?Levin:',r'Menzhinsky|Yagoda|Kazakov|lysates|flowers|office|smell|heart|dacha')
put('F9a','Kryuchkov','the deaths of the old writer and his son','m38.txt',20459,60000,r'^\s*Kryuchkov:',r'Gorky|Maxim|Peshkov|cold|wine|bench|Yagoda|bonfire|grippe|Levin')
put('F9b','Pletnev','the death of the old writer','m38.txt',20459,60000,r'^\s*(Dr\. )?Pletne?v:',r'Gorky|Yagoda|Levin|camphor|pneumonia|digitalis|heart|threat')
put('F10a','Bessonov','arranging a secret meeting abroad with the exiled leader','m38.txt',3004,5020,r'^\s*Bessonov:',r'Krestinsky|Trotsky|Meran|meeting|letter|Sedov|Johanson|hotel')
put('F10b','Krestinsky','the secret meeting abroad with the exiled leader','m38.txt',17044,20459,r'^\s*Krestinsky:',r'Meran|Trotsky|Sedov|hotel|Bessonov|passport|meeting|Kissingen')
