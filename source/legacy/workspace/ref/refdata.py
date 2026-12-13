# Stewards Reference content. Numbers are engine rules and identical in every setting; only nouns are skinned.
def T(h,rows,cls=''): return {'h':h,'rows':rows,'cls':cls}
DATA={}
CONSTANT=1
DATA['fantasy']=dict(
 intro="Quick tables for the Steward: roll or pick what fits. Rules are a framework. Decide fast, favor the players.",
 banner=("the Steward at work","Wide banner, about 6.4:1 (7.5 × 1.2 in). A hooded Steward seated behind a tall screen with dice, a candle, a skull and a stack of maps spread across a long table, seen straight on, centered, with plenty of empty white space to the left and right edges."),
 secs=[
  ('Difficulty Checks',"",
   T(['EASY','STANDARD','HARD','HEROIC'],[['8','12','16','20']],'dcs'),
   "Use 12 for a fair chance, 16 when it is hard or dangerous, 20 for heroic. Fight: the target's Defense. Person: 10 + their Modifier."),
  ('Foe encounters',"",
   T(['1d8','FOE','HOW MANY'],[['1','Swarm (rats, bats, bees)','1d4 swarms'],['2','Raiders (goblins, thugs)','2d4'],['3','Soldiers (bandits, guards)','1d6'],['4','Mindless (skeletons, automatons)','1d6'],['5','Predator (giant spider, beast)','1 or 2'],['6','Corrupted (ghouls, infected)','1d4'],['7','Brute (ogre, troll)','1'],['8','Haunt (wraith, banshee)','1']])),
  ('Wandering trouble',"",
   T(['1d6','SOMETHING WANDERS IN'],[['1','Foes arrive hunting you (roll Foe encounters)'],['2','Foes arrive fleeing something worse'],['3','A scout who will tell the others you are here'],['4','A traveler or prisoner who wants a trade'],['5','A strange sound, smell or light nearby'],['6','Nothing yet. Your light burns down one more turn']])),
  ('Loot table',"",
   T(['1d6','LOOT'],[['1-2','Nothing'],['3-4','1d6 × 5 coins'],['5','A useful item: tool, ration or light'],['6','A trinket worth 1d6 × 10 (1 slot)']])),
  ('How much treasure',"Rolls on the Rules Treasure table.",
   T(['DANGER','EXAMPLE','ROLLS'],[['Easy','Swarms, a lone raider','1'],['Normal','A band, or a trap and a guard','2'],['Deadly','A brute, a haunt, a boss','3, plus a boon item']])),
  ('Items with boons',"Roll 1d8 to see which item you found. Then give it its boon: choose one from the boon list in the Rules, or roll 1d12 for a random one. If the item holds more than one boon, do this for each.",
   T(['1d8','ITEM','HOLDS','VALUE'],[['1','Scroll or ritual page','One-shot boon','50'],['2','Sealed charm','One-shot boon','50'],['3','Wand','1 boon, 1d6 charges','200'],['4','Rod or talisman','1 boon, 1d6 charges','200'],['5','Prayer book','2 boons, reusable','200'],['6','Spellbook','3 boons, reusable','300'],['7','Cursed relic','1 boon with a catch','250'],['8','Strange gift','One-shot boon you choose','50']])),
  ('Traps & hazards',"Describe the signs. Careful heroes may skip the roll.",
   T(['1d6','TRAP','DC','EFFECT'],[['1','Pit','Brawn&nbsp;12','1d6 Brawn, you are stuck'],['2','Dart or blade','Brawn&nbsp;12','1d4 Brawn'],['3','Falling stones','Brawn&nbsp;12','1d6 Brawn, and it is loud'],['4','Illusion or lure','Brain&nbsp;12','1d4 Brain, lose a turn'],['5','Alarm','Brain&nbsp;8','Wanderers arrive at once'],['6','Curse or gas','Brain&nbsp;16','1d6 Brain']])),
  ('Adventure seeds',"",
   T(['1d6','PLACE','TWIST','HOOK'],[['1','A sunken chapel','The dead walk','A missing person'],['2','An abandoned mill','A rival band arrives','A stolen source book'],['3','A watchtower','The floor is flooding','A debt to clear'],['4','A cavern market','Someone wants out','A map from a dying stranger'],['5','A ruined keep','Something rings at night','A plea from a village'],['6','A flooded crypt','A trap guards something else','A chest and a missing key']])),
  ('Optional rules',"Use when your table wants a firmer clock.",
   T(['RULE','OPTION'],[['Breather clock','Reset Catch Your Breath once per week of game time, or once per story arc, instead of once per milestone.']])),
 ])


# ---- other settings: same numbers, new nouns ----
BASE=DATA['fantasy']
def skin(foes,coin,wander,carry,items,traps,seeds,banner,intro=None):
    secs=[]
    for sec in BASE['secs']:
        t=sec[0]
        if t=='Foe encounters':
            rows=[[str(i+1),f,c] for i,(f,c) in enumerate(zip(foes,[r[2] for r in sec[2]['rows']]))]
            secs.append((t,sec[1],T(sec[2]['h'],rows)))
        elif t=='Wandering trouble':
            secs.append((t,sec[1],T(sec[2]['h'],[[str(i+1),x] for i,x in enumerate(wander)])))
        elif t=='Loot table':
            rows=[['1-2','Nothing'],['3-4',f'1d6 × 5 {coin}'],['5',carry[0]],['6',carry[1]]]
            secs.append((t,sec[1],T(sec[2]['h'],rows)))
        elif t=='How much treasure':
            secs.append(sec)
        elif t=='Items with boons':
            secs.append((t,sec[1],T(sec[2]['h'],[[str(i+1)]+r for i,r in enumerate(items)])))
        elif t=='Traps & hazards':
            secs.append((t,sec[1],T(sec[2]['h'],[[str(i+1)]+r for i,r in enumerate(traps)])))
        elif t=='Adventure seeds':
            secs.append((t,sec[1],T(sec[2]['h'],[[str(i+1)]+r for i,r in enumerate(seeds)])))
        else: secs.append(sec)
    return dict(intro=intro or BASE['intro'],banner=banner,secs=secs)
WCOM=['Foes arrive hunting you (roll Foe encounters)','Foes arrive fleeing something worse']
ITEMS_TAIL=[['Cursed relic','1 boon with a catch','250'],['Strange gift','One-shot boon you choose','50']]
def items(a,b,c,d,e,f): 
    return [[a,'One-shot boon','50'],[b,'One-shot boon','50'],[c,'1 boon, 1d6 charges','200'],[d,'1 boon, 1d6 charges','200'],[e,'2 boons, reusable','200'],[f,'3 boons, reusable','300']]+ITEMS_TAIL
SEEDKEYS=lambda P,T_,H:[[P[i],T_[i],H[i]] for i in range(6)]
def trapset(pit,dart,fall,lure,alarm,curse):
    return [[pit,'Brawn&nbsp;12','1d6 Brawn, you are stuck'],[dart,'Brawn&nbsp;12','1d4 Brawn'],[fall,'Brawn&nbsp;12','1d6 Brawn, and it is loud'],[lure,'Brain&nbsp;12','1d4 Brain, lose a turn'],[alarm,'Brain&nbsp;8','Wanderers arrive at once'],[curse,'Brain&nbsp;16','1d6 Brain']]
DATA['western']=skin(
 ['Swarm (rats, bats, wasps)','Raiders (outlaws, rustlers)','Soldiers (deputies, hired guns)','Mindless (skeletons, scarecrows)','Predator (mountain lion, giant rattler)','Corrupted (ghouls, infected)','Brute (grizzly, bruiser)','Haunt (ghost, phantom rider)'],'coins',
 WCOM[:1]+[WCOM[1]]+['A rider who will tell the others you are here','A drifter or prisoner who wants a trade','A strange sound, smell or light on the wind','Nothing yet. Your lantern burns down one more turn'],
 ['A useful item: tool, ration or light','A trinket worth 1d6 × 10 (1 slot)'],
 items('Prayer card or ritual page','Sealed charm','Dowsing rod','Rattle or talisman','Medicine book','Family Bible'),
 trapset('Pit or open shaft','Snare or spikes','Cave-in or falling rocks','Mirage or lure','Alarm (cans on a wire)','Hex or bad air'),
 SEEDKEYS(['A ghost-town church','An abandoned mine','A water tower','A canyon trading post','A burned ranch','A flooded silver mine'],['The dead walk','A rival gang arrives','The tunnel is flooding','Someone wants out','Something rings at night','A trap guards something else'],['A missing person','A stolen medicine book','A debt to clear','A map from a dying stranger','A plea from a town','A chest and a missing key']),
 ("the Steward at work","Wide banner, about 6.4:1 (7.5 × 1.2 in). A dealer behind a poker table with a lantern, a skull, dice, a rolled map and a deck of cards spread across the green baize, seen straight on, centered, with plenty of empty white space to the left and right edges."))
DATA['scifi']=skin(
 ['Swarm (rats, bats, drones)','Raiders (thugs, pirates, smugglers)','Soldiers (guards, mercenaries)','Mindless (robots, automatons)','Predator (giant spider, mutant beast)','Corrupted (ghouls, infected)','Brute (bruiser, cyborg)','Haunt (wraith, rogue AI)'],'credits',
 ['Foes arrive hunting you (roll Foe encounters)','Foes arrive fleeing something worse','A scout who will tell the others you are here','A stranded traveler or prisoner who wants a trade','A strange sound, signal or light nearby','Nothing yet. Your lamp drains one more turn'],
 ['A useful item: tool, ration or light','A trinket worth 1d6 × 10 (1 slot)'],
 items('Data chip','Single-use gadget','Ray gun','Scanner or relic','Datapad','Source drive'),
 trapset('Open hatch or pit','Laser grid or blade','Collapsing deck','Hologram lure','Alarm','Mind hack or gas'),
 SEEDKEYS(['A derelict station','An abandoned mining rig','A crashed freighter','A black-market bazaar','A dead colony dome','A drifting hulk'],['The crew is infected','A rival crew arrives','The hull is breaching','Someone wants out','Something pings at night','A trap guards something else'],['A missing crewmate','A stolen source drive','A debt to clear','A signal from a dying stranger','A plea from a colony','A locked crate and a missing code']),
 ("the Steward at work","Wide banner, about 6.4:1 (7.5 × 1.2 in). A hooded game master at a metal console behind a tall folding screen with dice, a skull, a holo-map, a datapad and a mug spread across a long table, seen straight on, centered, with plenty of empty white space to the left and right edges."))
DATA['modern']=skin(
 ['Swarm (rats, bats, bees)','Raiders (thugs, gangsters)','Soldiers (guards, mercenaries)','Mindless (drones, animatronics)','Predator (giant spider, mutant beast)','Corrupted (ghouls, infected)','Brute (bruiser, enforcer)','Haunt (ghost, poltergeist)'],'cash',
 ['Foes arrive hunting you (roll Foe encounters)','Foes arrive fleeing something worse','A lookout who will tell the others you are here','A stranger or captive who wants a trade','A strange sound, smell or light nearby','Nothing yet. Your flashlight dims one more turn'],
 ['A useful item: tool, ration or light','A trinket worth 1d6 × 10 (1 slot)'],
 items('Burner phone or flash drive','Sealed envelope','Scanner','Radio or talisman','Case file','Laptop'),
 trapset('Open manhole or pit','Tripwire or blade','Falling debris','Decoy or lure','Alarm','Hex or gas leak'),
 SEEDKEYS(['A condemned church','An empty warehouse','A water tower','A night market','A burned-out motel','A flooded subway tunnel'],['The dead walk','A rival crew arrives','The tunnel is flooding','Someone wants out','Something rings at night','A trap guards something else'],['A missing person','A stolen case file','A debt to clear','A tip from a dying stranger','A plea from a neighbor','A locked safe and a missing key']),
 ("the Steward at work","Wide banner, about 6.4:1 (7.5 × 1.2 in). A game master at a cluttered table at night with a desk lamp, a laptop, a skull, a radio, dice and a pinned city map spread across it, seen straight on, centered, with plenty of empty white space to the left and right edges."))
DATA['victorian']=skin(
 ['Swarm (rats, bats, crows)','Raiders (cultists, grave-robbers)','Soldiers (guards, mercenaries)','Mindless (skeletons, automatons)','Predator (vampire, giant wolf)','Corrupted (ghouls, plague victims)','Brute (werewolf, brute)','Haunt (ghost, banshee)'],'sovereigns',
 ['Foes arrive hunting you (roll Foe encounters)','Foes arrive fleeing something worse','A watcher who will tell the others you are here','A traveler or prisoner who wants a trade','A strange sound, smell or light in the fog','Nothing yet. Your lamp burns down one more turn'],
 ['A useful item: tool, ration or light','A trinket worth 1d6 × 10 (1 slot)'],
 items('Prayer card or ritual page','Sealed charm','Dowsing rod','Rattle or talisman','Medical journal','Grimoire'),
 trapset('Open cellar or pit','Needle or razor trap','Falling masonry','Spirit lure','Alarm bell','Curse or gas'),
 SEEDKEYS(['A derelict chapel','An abandoned mill','A clock tower','A fog-bound wharf','A ruined abbey','A flooded catacomb'],['The dead walk','A rival society arrives','The cellar is flooding','Someone wants out','Something tolls at night','A trap guards something else'],['A missing person','A stolen grimoire','A debt to clear','A letter from a dying stranger','A plea from the parish','A chest and a missing key']),
 ("the Steward at work","Wide banner, about 6.4:1 (7.5 × 1.2 in). A gaunt gentleman Steward seated behind a tall screen at a candlelit table with a skull, dice, a brass lamp, an open ledger and a rolled map spread across it, seen straight on, centered, with plenty of empty white space to the left and right edges."))
