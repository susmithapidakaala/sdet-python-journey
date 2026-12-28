results = [
    ("login_test", "PASS"),
    ("cart_test", "FAIL"),
    ("checkout_test", "PASS"),
    ("search_test", "FAIL"),
    ("profile_test", "PASS")
]
passedcount=0
failedcount=0
for test_name, status in results:
    if status == "FAIL" :
        print(f'Failed : {test_name}')
        failedcount+=1
    elif status == "PASS" :
        passedcount+=1
print(f'Passed: {passedcount}')
print(f'Failed: {failedcount}')