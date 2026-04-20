
print("----------------variable completed------------------ " )
a=1
b=2
c=a*b
print(c)

a='rakesh'
b='sahithi'
c=a+b
print(c)

c=10.5
e=2.30
f=c*e
print("float value is: " , f)

is_valid = True
print(type(a)) 

print("----------------------------------------Arithmetic OPERATORS------------------------------------------- " )

a=10
b=2
print('multiplication : ',a*b)
print('Addition : ',a+b)
print('substraction : ',a-b)
print('division : ',a/b)
print('division floor : ',a//b)
print('remainder : ',a%b)

print(" ")
print("-->multi calculation ")
salary = 50000
bonus = salary * 0.1
total = salary + bonus
print(total)

print(" ")
print("-->avg calculation ")
total_sales = 10000
num_orders = 4
avg = total_sales / num_orders
print(avg)

print(" ")
print("-->data validation ")
record_id = 102

if record_id % 2 == 0:
    print("Even ID")

######################################
print(" ")
print("-->real time example ")

record = {"price": "100", "quantity": 2}
price= int(record["price"])
quantity =record["quantity"]

total=price*quantity
if quantity != 0:
    avg_price=total/quantity
else:
    avg_price=0
print(avg_price)
######################################


print("----------------------------------------Comparison Operators------------------------------------------- " )

a=2
b=3

print('equal to : ',a==b)
print('not equal to : ',a != b)
print('Greater than : ',a>b)
print('Less than : ',a<b)
print('Greater than equal to : ',a>=b)
print('Less than equal to : ',a<=b)
print(5 < a < 20)   # False

a=2.3
if a>0 :
    print('a is existing positive values. that is : ' ,a)
elif a<0:
    print('a is existing negative values. that is : ' ,a)
else:
    print('a = ' ,a)


print("----------------------------------------Logical Operators (AND, OR, NOT)------------------------------------------- " )

print(" ")
print("-->AND")

record ={"age": 30, "salary":6000}
if record['age']>40 and record['salary']>3000:
    print("valid record")
else:
    print("invalid record")

print("👉 Use case:")
print("Apply multiple filters (like SQL WHERE clause")
print("Very common in ETL pipelines")


print(" ")
print("-->OR")

record ={"country":"INDIA","salary":5000}
if record['country']=="INDIA" or record['salary']>7000:
    print("valid record")
else:
    print("invalid record")

print(" ")
print("-->NOT")

name="" #RAKESH
if not name:
    print("invalid record-no value")
else:
    print("records value is : ", name)

print("""👉 Use case:
Process only successful transactions in pipelines--> BELOW""")

STATUS="FAILED"
if STATUS !="SUCCESS":
    print("Skip the record")

print("")
print("same example below")

STATUS="ABORT"
if not STATUS =="SUCCESS":
    print("skip the record")


print("⚠️ Critical Understanding (Interview Trap)\n not works on:\n None\nEmpty string ""\nEmpty list []\nEmpty dict {}\nZero 0")

record = {"age": 28, "salary": 40000, "country": "India"}

if (record["age"] > 25 and record["salary"] > 30000) or record["country"] == "US":
    print("Eligible record")



print("----------------------------------------🔷 Membership Operators (in, not in)------------------------------------------- " )
print("👉 These are used to check whether a value exists in a collection\n(list, set, string, dictionary keys)")


print("---->🔥 1. Filter Valid Countries (Very Common)")
valid_countries =["INDIA","USA","UK"]
record={"country": "INDIA"}

if record["country"] in valid_countries:
    print("valid_country")

########################################################
print("--->🔥 3. String Search (Log Processing)")
log = "ERROR: Connection failed"

if "ERROR" in log:
    print("Capture this log")

########################################################
print("--->🔥 4. Dictionary Key Check (VERY IMPORTANT)")

record ={"id":100, "name":"rakesh", "age":20}

if "gender" not in record:
    print("column not present in table")

########################################################
if "india" in ["India", "USA"]:   # False 
    print("false")

########################################################



valid_status = {"SUCCESS", "PENDING"}

record = {"status": "FAILED", "country": "India"}

if record["status"] in valid_status and record["country"] in ["India", "USA"]:
    print("Process record")
else:
    print("Reject record")

########################################################


print("----------------------------------------🔷 Identity Operators (is, is not)------------------------------------------- " )

print("🔥 Why This Matters in Data Engineering\n👉 Mainly used for:\nNULL handling (None)\nData validation\nAvoiding bugs in comparisons")

print("-->NULL check")


value = None

if value is None:
    print("Missing data")

########################################################

record = {"name": "Rakesh"}

if record.get("email") is None:
    print("Email missing")




a = [1,2]
b = [1,2]

print(a == b)   # True (values equal) -->Value equality
print(a is b)   # False (different objects) -->Memory identity



record = {"price": None, "quantity": 2}

if record["price"] is None:
    print("Reject record - missing price")
else:
    total = record["price"] * record["quantity"]
    print("Total:", total)


print("----------------------------------------🔷 Assignment Operators------------------------------------------- " )

print(
    """ 👉 You’ve only seen basic =, but not the full usage

✅ Assignment Operators List
Operator	Meaning	Example
=	Assign value	a = 10
+=	Add & assign	a += 5
-=	Subtract & assign	a -= 2
*=	Multiply & assign	a *= 3
/=	Divide & assign	a /= 2
//=	Floor divide assign	a //= 2
%=	Modulus assign	a %= 2 """
)





####################################################
print("")
print("-->🔥 1. Record Counter (VERY COMMON)")
counter =0

for i in range(5):
    counter =counter+1
    #counter +=1
    print(counter)
#Counting processed records in pipelines

####################################################
print("")
print("-->🔥 2. Running Total (Aggregation)")

total=0
values =[100,200,300,400]

for v in values:
    total+=v

    print(total)