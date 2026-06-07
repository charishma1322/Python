Std={
    101:'Scott',102:'Miller',103:'Adams',104:'James',105:'David'
}
print(Std)
Std[106]='Xyz'
print(Std)
del Std[101]
del Std[106]
print(Std)
#Check 101,104,105
print(101 in Std)
print(102 in Std)
print(105 in Std)