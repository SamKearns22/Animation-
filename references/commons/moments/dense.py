import datetime as dt, subprocess, time, os
B="https://exposure.api.redbee.live:443/v1/customer/UKParliament/businessunit/ParliamentLive/content/asset/6b3896a1-a7a5-4957-8b9f-56b83126612a_0D62A9b/thumbnail"
runs={"pm_reads":("11:56:00",3,20),"kb_jab":("12:11:20",3,20),"speaker_props":("12:26:04",2,18),
      "bob_hillier":("12:27:52",2,18),"davey":("12:29:00",3,20),"bird_rose":("14:00:20",3,20),
      "pm_answers_back":("12:39:40",3,18)}
for name,(t0,step,n) in runs.items():
    os.makedirs(f"/tmp/hoc/dense/{name}",exist_ok=True)
    t=dt.datetime.strptime("2026-12-17 "+t0,"%Y-%m-%d %H:%M:%S")
    for i in range(n):
        tt=t+dt.timedelta(seconds=i*step); f=f"/tmp/hoc/dense/{name}/{tt:%H%M%S}.jpg"
        if not os.path.exists(f):
            subprocess.run(["curl","-sL","-A","animation-research/1.0","-o",f,f"{B}?w=1280&time={tt:%Y-%m-%dT%H:%M:%S}Z"]); time.sleep(0.7)
print("done")
