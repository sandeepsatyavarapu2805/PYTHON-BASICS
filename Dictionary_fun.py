# dictionary functions

dict = {
    "Name" : "S.Sandeep",
    "CGPA" : 9.8,
    "Marks" : { # nested dictionaries can also be written
        "phy" : 98,
        "maths" : 97,
        "chem" : 86,
    }
}

print(dict.keys()) #returns all keys
print(dict.values()) #returns all values
print(dict.items()) #returns all keys and values as pairs in tuples
print(dict.get("Marks").get("maths")) #returns the value of the asked key

dict["Marks"].update({"chem" : 99}) # modifies the dictionary either it adds or modifies existing one
print(dict)

# we can also do this
print(list(dict.keys()))
pair1 = tuple(dict.items())
pair2 = list(dict.items())
print(pair1[0],pair2)