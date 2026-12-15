from fastapi import FastAPI,Depends,HTTPException,Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session,joinedload
from sqlalchemy import or_,desc
from .db import Base,engine,get_db
from .models import Player,Club
from .seed import seed
app=FastAPI(title="PSL Player Intelligence API",version="0.1.0",description="Demo records are synthetic; not official PSL statistics.")
app.add_middleware(CORSMiddleware,allow_origins=["*"],allow_methods=["*"],allow_headers=["*"])
@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)
    db=next(get_db())
    try: seed(db)
    finally: db.close()
def score(p):
    per90=lambda x:x/max(p.minutes,1)*90
    return round(max(0,min(100,50+per90(p.goals)*3+per90(p.assists)*2+per90(p.key_passes)*.35+per90(p.tackles)*.25+per90(p.interceptions)*.2)),1)
def out(p):
    return {"id":p.id,"full_name":p.full_name,"position":p.position,"age":p.age,"nationality":p.nationality,"shirt_number":p.shirt_number,"club":p.club.name,"appearances":p.appearances,"minutes":p.minutes,"goals":p.goals,"assists":p.assists,"yellow_cards":p.yellow_cards,"red_cards":p.red_cards,"shots":p.shots,"key_passes":p.key_passes,"tackles":p.tackles,"interceptions":p.interceptions,"rating":score(p),"source_name":p.source_name,"is_demo":p.is_demo}
@app.get("/health")
def health(): return {"status":"ok"}
@app.get("/api/dashboard")
def dashboard(db:Session=Depends(get_db)):
    ps=db.query(Player).options(joinedload(Player.club)).all()
    return {"competition":"South African Premier Soccer League","season":"2026/27","players_tracked":len(ps),"clubs_tracked":db.query(Club).count(),"goals":sum(p.goals for p in ps),"assists":sum(p.assists for p in ps),"top_scorers":[out(p) for p in sorted(ps,key=lambda x:x.goals,reverse=True)[:5]],"data_status":"DEMO DATA — synthetic sample records"}
@app.get("/api/clubs")
def clubs(db:Session=Depends(get_db)):
    return [{"id":c.id,"name":c.name,"short_name":c.short_name,"city":c.city,"player_count":len(c.players)} for c in db.query(Club).options(joinedload(Club.players)).all()]
@app.get("/api/players")
def players(q:str|None=None,position:str|None=None,club_id:int|None=None,sort:str=Query("goals",pattern="^(goals|assists|rating|minutes|name)$"),limit:int=Query(50,ge=1,le=200),db:Session=Depends(get_db)):
    query=db.query(Player).options(joinedload(Player.club))
    if q: query=query.filter(or_(Player.full_name.ilike(f"%{q}%"),Player.nationality.ilike(f"%{q}%")))
    if position: query=query.filter(Player.position.ilike(position))
    if club_id: query=query.filter(Player.club_id==club_id)
    rows=query.all()
    rows.sort(key=(lambda p:score(p)) if sort=="rating" else (lambda p:p.full_name.lower()) if sort=="name" else (lambda p:getattr(p,sort)),reverse=sort not in ("name",))
    return [out(p) for p in rows[:limit]]
@app.get("/api/players/{pid}")
def player(pid:int,db:Session=Depends(get_db)):
    p=db.query(Player).options(joinedload(Player.club)).filter(Player.id==pid).first()
    if not p: raise HTTPException(404,"Player not found")
    return out(p)
@app.get("/api/compare")
def compare(ids:str,db:Session=Depends(get_db)):
    try: wanted=[int(x) for x in ids.split(",")]
    except ValueError: raise HTTPException(400,"ids must be comma-separated integers")
    if len(wanted)<2 or len(wanted)>4: raise HTTPException(400,"Compare 2–4 players")
    rows=db.query(Player).options(joinedload(Player.club)).filter(Player.id.in_(wanted)).all()
    if len(rows)!=len(wanted): raise HTTPException(404,"Player not found")
    return [out(p) for p in rows]
@app.get("/api/scouting")
def scouting(position:str|None=None,max_age:int=23,min_minutes:int=300,db:Session=Depends(get_db)):
    rows=db.query(Player).options(joinedload(Player.club)).filter(Player.age<=max_age,Player.minutes>=min_minutes).all()
    if position: rows=[p for p in rows if p.position.lower()==position.lower()]
    return sorted([out(p) for p in rows],key=lambda p:p["rating"],reverse=True)
