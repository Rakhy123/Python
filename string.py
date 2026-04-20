name = "Rakesh"
print(name)

text ="rakesh is the name"
print(text)

text ='rakesh is the name'
print(text)


name ='ABCDEF'
print(name[0])
print(name[2])
##print(name[2,4]) #error
print(name[2:5]) # 2nd-4th idx--5th will not print
print(name[0:]) #ABCDEF
print(name[-4:]) #CDEF
print("----------------1-------")
print(name[:-2]) #ABCD --skips last 2
print(name[:-3]) #ABC ---skips last 3
print(name[1:-3]) #BC ---skips last 3
print(name[-4:-1]) #CDE
print(name[-4:1]) #NULL

print("------------- 2nd parameter-used to SKIPPING factor reverse (or) sequence----------")
print(name[2::4]) #C  --prints only starting & every 4th idx will SKIPPED
print(name[-4::]) #CDEF
print(name[-4::1]) #CDEF
print(name[-4::-1]) #CBA
print("-------------2----------")
print(name[::-1]) #FEDCBA ---reverse
print(name[::-2]) #FDB ---reverse --reverse (skip 2,4,6..)
print(name[0::2]) #ACE --not reverse--(skip 2,4,6..)
print(name[0::3]) #ADGJ --not reverse--(skip 3,6,9..)
print("-------------3----------")
print(name[-3::-1]) #last 3 in reverse
print(name[::-1]) #reverse
print(name[::-2]) #reverse (skip 2,4,6..)
print(name[::-2]) #FDB ---reverse --reverse (skip 2,4,6..)


##################################################################################

#usecase -1
date="20-10-2026"
print("Date : "+date[:2])
print("Month : "+date[3:5])
print("Year : "+date[6:])

##############like instr-----FIND()
print("-->(FIND)--string.find(substring, start, end)") ##used to find the index
print(date.find("-",4))


if date.find("-", 6) == -1:
    print("Invalid format or missing separator in year part")

################- IN & FIND--######################################################
text = "ERROR: Disk full"
print("\n",text)
print('error' in text.lower()) #True

print("\n---->Error count")
log = "ERROR ERROR WARNING"
print(log.count("ERROR"))   # 2


text = "data engineer"
print("eng" in text)      # True (boolean)
print(text.find("eng"))   # 5 (index)

##########string.split(separator, maxsplit)-#######################################
print("-->(SPLIT)-string.split(separator, maxsplit)")
data=date.split("-")
print(data)                 #['20', '10', '2026']
date,month,year=date.split("-")
print("month is-->"+date)
print("month is-->"+month)
print("month is-->"+year)


text = "A-B-C-D"
print(text.split("-", 2))

text = "A  B   C"
text.split()   # handles multiple spaces automatically

log = "ERROR:2026:FILE"
log.split(":", 1)   # controlled split

###################-JOIN-########################################################
print(""" ---JOIN---->
heavily used in ETL, logs, file handling
👉 It combines elements of a list into a single string using a separator.
separator.join(iterable)
      
separator → what you want between elements
iterable → list/tuple (must contain strings)
      """)

row =["100","rakesh","M"]
csv_file=",".join(row)
print("converted CSV data--> "+csv_file+"\n")



## Cleaning + joining
data = ["  A ", " B ", " C "]
cleaned = [x.strip() for x in data]
result = ",".join(cleaned)
print(result+ "\n")




###################-CASE-########################################################
print("\n🔷 4. String Methods (VERY IMPORTANT)")

NAME="Hyderabad"
print(NAME)
print(NAME.upper()) ###avoid duplicates (hyd, HYD, Hyd)
print(NAME.lower())
print(NAME.swapcase())

status = "shipped"
if status.upper() == "SHIPPED":
    print("Order processed\n")

#########TRIM-STRIP -(Data Cleaning)#######################

text = "  Rakesh  "

print(text.strip())   # both sides
print(text.lstrip())  # left only
print(text.rstrip())  # right only

text = "xxRakeshxx"
print(text)
print(text.strip("x"))

########## Replace (Data Cleaning)#################################################################

print('syntax-->replace("old", "new")\n')
text = "2026-10-20"
print(text.replace("-", "/"))

data = "NULL"
cleaned = data.replace("NULL", "0")
print(cleaned)


##another scenario
text = "aaa"
print(text.replace("a", "b"))
print(text.replace("a", "b", 1))



############################startswith())→ Check prefix######################################
file = "data_2026.csv"

if file.startswith("data_"):
    print("startswith()-->Process file")

####
raw = "  ERROR: Disk Full  "
cleaned = raw.strip()
if cleaned.upper().startswith("ERROR"):
    print("Critical issue:", cleaned.replace("ERROR:", "").strip())


###########################--endswith())→ Check end--#######################################

file="data.csv"
if file.endswith(".csv"):
    print("endswith()-->Process csv file")





####################🔷 5. String Formatting (VERY IMPORTANT)######################################################################
print("\n🔷 5. String Formatting (VERY IMPORTANT)")

name="rakesh"
salary =5000
print(f"{name} earns : {salary}")

query=f"select * from employee where salary >{salary}"

################6. String Comparison######################################################
print("\n🔷 6. String Comparison")
print("apple" > "banana")  
print("a"<"b")

print("100" > "20")   # False ❌ (👉 Lexicographical (dictionary order))
print(100>200)


################-Encoding & Decoding--######################################################
print("\n🔷 7. Encoding & Decoding (ADVANCED + IMPORTANT)")

text = "data1234"
encoded = text.encode("utf-8")
print(f"encoded value is--> {encoded}")
decoded = encoded.decode("utf-8")
print(f"decoded value is--> {decoded}")


################-Encoding & Decoding--######################################################
print("\n🔷 8. String Validation Methods")

data="123"
print("Checking for is it letters ? -->" , data.isalpha())
print(f"Checking for is it Number  ? --> {data.isdigit()}")

data=123
print(data.is_integer())
#print(data.isdigit()) --Error
#print(data.isalpha()) --Error

print(str(data).isalpha()) #false
print(str(data).isalnum()) #true









################-Real time examples--######################################################
print("\n🔥 Problem 1: Dirty Data")
record = " India ", "india", "INDIA"

cleaned = [x.strip().lower() for x in record]
print(cleaned)

cleaned_unique = list(set(x.strip().lower() for x in record))
print(cleaned_unique)

print("\n🔥 Problem 2: Mixed Types ")

salary="5000"
print(int(salary))

print("\n🔥 Problem 3: How to handle empty / null values?\n")
value = "   "
if not value or value.strip() == "":
    print("Invalid value -> NO VALUE\n")





###################################################################
print("\n🔷 12. Real ETL Pipeline Example")

record = " 101, Rakesh , 50000 "
result=record.split(",")
print(result)
emp_id=result[0]
name=result[1]
salary=int(result[2])

if name.isalpha() and salary>1000:
    print(f"valid record-->({name} earns {salary} rupees.)")
else:
    print("invalid record\n")


###################################################################
print("\n🔥 Problem : Real time records validation\n")
records_list = [
    " 101, Rakesh , 50000 ",
    "102,Anil,25000",
    "103, ,40000",
    "104,John,abc"
]



valid_rec=[]
invalida_rec=[]

for record in records_list:
    record=record.strip()
    fields=record.split(",")

    if len(fields) != 3:
        invalida_rec.append(record)        
        print("invalid recors : some fields are missing")
        continue

    emp_id =fields[0].strip()
    name=fields[1].strip()
    salary_str=fields[2].strip()

    if not emp_id.isdigit() or not salary_str.isdigit() or not name:
        invalida_rec.append(record)
        continue
    salary=int(salary_str)
    
    if salary>1000:
        #valid_rec.append(record)
        valid_rec.append([emp_id,name,record]) #--store as list
    else:
        print("invalid record : condition mismatch")
        invalida_rec.append(record)   
        
print("valid:" , valid_rec)
print("invalid:" , invalida_rec)


#############################################################################

# slow ❌
res = ""
for x in ["A","B","C"]:
    res += x

# fast ✅
res = "".join(["A","B","C"])