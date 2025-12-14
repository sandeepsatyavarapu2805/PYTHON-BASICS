# dictionaries are used to store values in key:value pairs . They are similar to structures in C
# They are unordered,mutable and of course do not allow multiple keys

dict = {
    "Name" : "S.Sandeep",
    "CGPA" : 9.8,
    "Marks" : { # nested dictionaries can also be written
        "phy" : 98,
        "maths" : 97,
        "chem" : 86,
    }
}

dict["Name"] = "Arjun" # to add or modify values
dict["Batch"] = "CSE"
print(dict["Marks"])
print(dict)