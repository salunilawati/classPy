# tuple is immutable datatype in pythone
a=(1,5,789,456,789,"Esther","Salvika")#list has big braces whereas tuple has small braces
b=(76,)#use comma in single value
print(type(a[2]))

#TUPLE METHODS

print(a)
no = a.count(789)
print(no) #count() method returns the number of
                #occurrences of the specified value in the tuple.
i = a.index(789)
print(i) #index() method returns the index of the 
         #first occurrence of the specified value in the

repeated  =a*2
print(repeated)