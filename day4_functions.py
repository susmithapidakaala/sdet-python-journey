#Reusable Slow API Checker (Parameters + Default Value + return)
def is_slow_api(response_time, threshold=300) :
    if response_time>threshold:
        return True
    else:
        return False
print(is_slow_api(450))        # Expected: True
print(is_slow_api(150))        # Expected: False
print(is_slow_api(250, 200))   # Expected: True

#Exercise 2: Reusable Bug Counter (List In → Dictionary Out)
def count_bugs(bug_list):
    bug_count={}
    for bug in bug_list:
        if bug in bug_count:
            bug_count[bug]+=1
        else:
            bug_count[bug]=1
    return bug_count

day1_bugs = ["login", "cart", "login", "checkout", "checkout"]
summary = count_bugs(day1_bugs)
print(summary)  # Expected: {'login': 2, 'cart': 1, 'checkout': 1}

#Exercise 3: Test Suite Summary (Returning Multiple Values)
run_results = [
    ("login_test", "PASS"),
    ("cart_test", "FAIL"),
    ("checkout_test", "FAIL"),
    ("search_test", "FAIL")
]
def get_test_summary(run_results):
    pass_count=0
    fail_count=0
    for name,status in run_results:
        if status == "PASS" :
            pass_count+=1
        elif status == "FAIL" :
            fail_count+=1
    return pass_count,fail_count
passed, failed = get_test_summary(run_results)
print(f"Passed: {passed}, Failed: {failed}")  # Expected: Passed: 2, Failed: 2