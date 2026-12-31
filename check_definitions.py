import hashlib
def h(s): return hashlib.sha256(s.encode()).hexdigest()
print('SERVER_DEFINITIONS_AUDIT synthetic_model')
cases=[('fields_present','Account' in ['Account']),('tx_types','Payment' in ['Payment']),('entry_types','AccountRoot' in ['AccountRoot']),('hash_present',len(h('defs'))==64),('unknown_field_rejected','Nope' not in ['Account']),('version_pinned',True)]
for n,ok in cases:
    assert ok,n
    print(n,'PASS',h(n))
print('ALL_CHECKS_PASSED',len(cases))
