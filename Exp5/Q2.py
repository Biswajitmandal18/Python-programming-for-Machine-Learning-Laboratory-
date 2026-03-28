list=[10,12,14,16,45,14]
tup=(2,4,6,7,9,8) 
dict={
"name":"biswa",
"sec":"AIML-E",
"class":"Btech"
}
set={12,45,36,78,95}

for i in list:
    print("List elements:",i) 
for t in tup:
    print("tuple elemnts:",t) 
for k,v in dict.items():
    print("dictionary elements:",k,v)
for s in set:
    print("Set elements:",s)