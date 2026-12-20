import os
import numpy as np
import pandas as pd

SEED = 20261219
N_RESPONDENTS = 1000
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "data", "simulated")
os.makedirs(OUT, exist_ok=True)

# Reproducible synthetic consumer survey and choice-task data.
# These records are simulated and are NOT real survey responses.
rng = np.random.default_rng(SEED)
n = N_RESPONDENTS

age_groups = ["18-24", "25-30", "31-35", "36-40"]
age = rng.choice(age_groups, n, p=[.30,.32,.22,.16])
city_tier = rng.choice(["Metro","Tier 1","Tier 2","Tier 3"], n, p=[.35,.28,.25,.12])
employment = rng.choice(["Student","Salaried","Self-employed","Business owner","Freelancer","Not employed"], n,
                        p=[.22,.46,.12,.07,.08,.05])
gender = rng.choice(["Woman","Man","Non-binary / prefer to self-describe","Prefer not to say"], n,
                    p=[.43,.53,.01,.03])
income_map = {
 "Student":["No personal income","Below ₹25,000","₹25,000–₹49,999"],
 "Salaried":["Below ₹25,000","₹25,000–₹49,999","₹50,000–₹99,999","₹1,00,000+"],
 "Self-employed":["Below ₹25,000","₹25,000–₹49,999","₹50,000–₹99,999","₹1,00,000+"],
 "Business owner":["₹25,000–₹49,999","₹50,000–₹99,999","₹1,00,000+"],
 "Freelancer":["Below ₹25,000","₹25,000–₹49,999","₹50,000–₹99,999"],
 "Not employed":["No personal income","Below ₹25,000","₹25,000–₹49,999"]
}
income = np.array([rng.choice(income_map[e]) for e in employment])
age_num = np.array([{"18-24":0,"25-30":1,"31-35":2,"36-40":3}[x] for x in age])
income_num = np.array([{"No personal income":0,"Below ₹25,000":1,"₹25,000–₹49,999":2,"₹50,000–₹99,999":3,"₹1,00,000+":4}[x] for x in income])
activity_latent = rng.normal(0,1,n) + .18*income_num - .08*age_num
activity = np.where(activity_latent>.9,"4–6 days/week",np.where(activity_latent>0,"2–3 days/week",
                    np.where(activity_latent>-.8,"Once a week","Less than once a week / inactive")))
digital = rng.normal(0,1,n)+.25*(age_num==0)+.15*(city_tier=="Metro")
gym = rng.normal(0,1,n)+.25*income_num+.15*(city_tier=="Metro")
scores = np.column_stack([.15+.35*gym,.10+.45*digital,.20+.25*gym+.20*digital,-.10+.15*digital])
probs = np.exp(scores)/np.exp(scores).sum(axis=1,keepdims=True)
formats = np.array(["Gym membership","Fitness app","Home workouts","Online coaching"])
primary_format = np.array([rng.choice(formats,p=p) for p in probs])
paid_prob = 1/(1+np.exp(-(-.7+.48*income_num+.25*activity_latent)))
paid = rng.random(n)<paid_prob
spend_levels = ["Below ₹500","₹500–₹999","₹1,000–₹1,499","₹1,500–₹2,499","₹2,500–₹4,999","₹5,000+"]
spend=[]
for i in range(n):
    if not paid[i]: spend.append("₹0")
    else:
        score=income_num[i]+(primary_format[i] in ["Gym membership","Online coaching"])*.7+rng.normal(0,.8)
        spend.append(spend_levels[int(np.clip(round(score),0,5))])
wtp_score=np.clip(income_num+(activity_latent>.4)*.7+rng.normal(0,.9,n),0,5)
wtp=np.array([spend_levels[int(np.clip(round(x),0,5))] for x in wtp_score])
status=np.where(paid,"Currently paying",np.where(rng.random(n)<.42,"Previously paid","Never paid"))
disc=np.where(status=="Previously paid","Yes",np.where(status=="Currently paying",np.where(rng.random(n)<.22,"Yes","No"),"Not applicable"))
reasons=["General health","Weight management","Muscle building","Mental well-being","Stamina / sports performance"]
barriers=["Lack of time","Lack of motivation","Subscription cost","Distance / accessibility","Lack of guidance","Difficulty staying consistent"]
disc_reasons=["Lack of usage","Cost / price increase","Lack of time","Lack of results","Service quality","Better alternative"]
primary_disc=[rng.choice(disc_reasons,p=[.27,.22,.20,.12,.10,.09]) if d=="Yes" else "Not applicable" for d in disc]
importance={}
for col,mu in [("Price_importance",4.1),("Convenience_importance",4.0),("Coaching_importance",3.3),
 ("Flexible_timing_importance",3.9),("Brand_reputation_importance",3.0),("Equipment_quality_importance",3.4),
 ("Personalisation_importance",3.2),("Progress_tracking_importance",3.1)]:
    importance[col]=np.clip(np.rint(rng.normal(mu,.85,n)),1,5).astype(int)

survey=pd.DataFrame({
 "respondent_id":[f"SYN{i:04d}" for i in range(1,n+1)],"data_status":"SYNTHETIC","age_group":age,
 "gender":gender,"city_tier":city_tier,"employment_status":employment,"monthly_personal_income_band":income,
 "exercise_frequency":activity,"primary_fitness_format":primary_format,
 "primary_motivation":rng.choice(reasons,n,p=[.30,.22,.20,.18,.10]),
 "primary_barrier":rng.choice(barriers,n,p=[.25,.20,.18,.12,.08,.17]),
 "subscription_status":status,"monthly_fitness_spend_band":spend,
 "maximum_considered_monthly_spend_band":wtp,"ever_discontinued_subscription":disc,
 "primary_discontinuation_reason":primary_disc,**importance
})
for col,rate in [("gender",.015),("monthly_personal_income_band",.025),("primary_barrier",.01)]:
    survey.loc[rng.random(n)<rate,col]=np.nan
survey.to_csv(os.path.join(OUT,"synthetic_consumer_survey_1000.csv"),index=False)

profiles=[
("Gym only",499,"Self-guided","Fixed schedule"),
("Gym only",999,"Group coaching","Flexible booking"),
("Gym only",1499,"Personal trainer","Anytime access"),
("Hybrid",499,"Group coaching","Anytime access"),
("Hybrid",999,"Personal trainer","Fixed schedule"),
("Hybrid",1499,"Self-guided","Flexible booking"),
("App / home only",499,"Personal trainer","Flexible booking"),
("App / home only",999,"Self-guided","Anytime access"),
("App / home only",1499,"Group coaching","Fixed schedule")]
profile_df=pd.DataFrame(profiles,columns=["service_format","monthly_price_inr","coaching_type","access_flexibility"])
profile_df.insert(0,"profile_id",[f"P{i}" for i in range(1,10)])
profile_df.to_csv(os.path.join(BASE,"data","raw","conjoint_profile_design.csv"),index=False)

uf={"Gym only":.10,"App / home only":-.05,"Hybrid":.20}
up={499:.45,999:.05,1499:-.55}
uc={"Self-guided":-.05,"Group coaching":.12,"Personal trainer":.20}
ux={"Fixed schedule":-.15,"Flexible booking":.08,"Anytime access":.18}
task_pairs=[(i,(i+1)%9) for i in range(9)]
rows=[]
for r in range(n):
    ps=rng.normal(1,.22); gt=rng.normal(0,.20); ct=rng.normal(0,.18); xt=rng.normal(0,.16)
    for task,(ia,ib) in enumerate(task_pairs,1):
        alts=[]
        for alt,pi in [("A",ia),("B",ib)]:
            f,p,c,x=profiles[pi]
            u=uf[f]+(gt if f=="Gym only" else 0)+up[p]*ps+uc[c]+ct*(c=="Personal trainer")+ux[x]+xt*(x=="Anytime access")
            alts.append((alt,pi,u))
        no_buy=-.28+.30*(ps-1)
        us=np.array([alts[0][2],alts[1][2],no_buy])
        pp=np.exp(us-us.max()); pp/=pp.sum()
        chosen=rng.choice(3,p=pp)
        for alt,pi,u in alts:
            f,p,c,x=profiles[pi]
            rows.append({"respondent_id":f"SYN{r+1:04d}","data_status":"SYNTHETIC","task_id":task,
             "alternative":alt,"profile_id":f"P{pi+1}","service_format":f,"monthly_price_inr":p,
             "coaching_type":c,"access_flexibility":x,"chosen":int(chosen==["A","B","Neither"][0 if alt=="A" else 1])})
        rows.append({"respondent_id":f"SYN{r+1:04d}","data_status":"SYNTHETIC","task_id":task,
         "alternative":"Neither","profile_id":"NONE","service_format":"No purchase","monthly_price_inr":0,
         "coaching_type":"No coaching","access_flexibility":"No access","chosen":int(chosen==2)})
pd.DataFrame(rows).to_csv(os.path.join(OUT,"synthetic_conjoint_choices_9000_tasks.csv"),index=False)
print("Synthetic datasets regenerated. No real survey responses are included.")
