# Set is an unordered(the order changes when set is modified) collection of items that are immutable(the values cannot be modified)

# in a set unhashable things like list and dictionary cannot be added since they are mutable while sets store immutable things

numbers = {1,2,3,2,3,"This is a set"}

print(type(numbers))
print(numbers)
print(len(numbers)) # returns the number of unique things stored in the set

# for an empty set initialisation
empty_set = set() # since if we keep {} with no elements interpreter takes it as a empty dictionary

#functions in set
numbers.add("Hello")
numbers.remove(2) # if wanted reomove thing is not there in set returns error for not getting error use discard to get none
print(numbers)

print(numbers.pop(),numbers.pop()) # removes an arbitrary value from the set
print(numbers)
numbers.clear() # clears the set
print(numbers)

set1 = {"hello","world",1,4,32,344}
set2 = {"hi","hello",344,"sandeep"}

union_set = set1.union(set2)
intersection_set = set1.intersection(set2)
difference_set = set1.difference(set2)

print(union_set,intersection_set,difference_set)