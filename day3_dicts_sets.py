#Count Bug Frequency (Pattern: Frequency Map)
bugs = ["login", "cart", "login", "checkout", "cart", "login"]
bugmap={}
for bug in bugs:
    if bug in bugmap :
         bugmap[bug]+=1
    else :
         bugmap[bug]=1
print(bugmap)

#Flag Slow API Endpoints (Pattern: Dict Traversal & Filter)
api_times = {
    "/login": 120,
    "/cart": 450,
    "/search": 80,
    "/checkout": 600
}
for endpoint,time in api_times.items():
     if time>300:
          print(f'"Slow API : {endpoint} {time} ms"')

#Exercise 3: Find Unexecuted Test Cases (Pattern: Set Difference)
planned = ["login", "cart", "checkout", "search", "profile"]
executed = ["login", "cart", "search"]
planned_set=set(planned)
executed_set=set(executed)
unexecuted_set=planned_set - executed_set
print(f'Unexecuted Test Cases {unexecuted_set}')

#QA Triage
today_results = {
    "login": "PASS",
    "cart": "FAIL",
    "checkout": "FAIL",
    "search": "PASS",
    "payment": "FAIL"
}

known_bugs = {"cart", "profile"}

new_bugs=set()
for name,status in today_results.items():
     if status == "FAIL" and name not in known_bugs :
          new_bugs.add(name)
#new_bugs=failed_today-known_bugs
print(new_bugs)
