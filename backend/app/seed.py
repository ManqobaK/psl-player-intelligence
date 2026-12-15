from .models import Club,Player
CLUBS=[("Johannesburg City FC","JHB","Johannesburg"),("Cape Metro FC","CPT","Cape Town"),("Durban United FC","DBN","Durban"),("Pretoria Athletic FC","PTA","Pretoria")]
# Synthetic sample rows: name, position, age, shirt, apps, mins, goals, assists, yellow, red, shots, key passes, tackles, interceptions.
ROWS=[
("Thabo Demo","Forward",24,9,18,1420,11,4,2,0,38,14,3,1),
("Lwazi Sample","Midfielder",22,8,20,1560,5,7,3,0,22,31,18,9),
("Kabelo Example","Defender",27,4,19,1630,1,2,4,0,8,12,41,26),
("Siyanda Test","Goalkeeper",25,1,16,1440,0,0,1,0,0,0,0,0),
("Neo Illustrative","Forward",20,9,14,870,6,3,1,0,24,8,4,2),
("Aphiwe Mock","Midfielder",26,8,17,1190,3,5,5,1,17,24,21,13)]
def seed(db):
    if db.query(Club).count(): return
    clubs=[]
    for n,s,c in CLUBS:
        x=Club(name=n,short_name=s,city=c);db.add(x);clubs.append(x)
    db.flush()
    for i,r in enumerate(ROWS):
        n,pos,age,num,apps,mins,g,a,y,red,shots,kp,t,inter=r
        db.add(Player(full_name=n,position=pos,age=age,shirt_number=num,club_id=clubs[i%4].id,appearances=apps,minutes=mins,goals=g,assists=a,yellow_cards=y,red_cards=red,shots=shots,key_passes=kp,tackles=t,interceptions=inter,source_name="DEMO",source_record_id=f"demo-{i+1}",is_demo=True))
    db.commit()
