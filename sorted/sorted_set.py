from sortedcontainers import SortedSet

sorted_list = SortedSet()
sorted_list.add('abcd')
sorted_list.add('aBc')
sorted_list.add('aBCd')
sorted_list.add('abcd')
sorted_list.add('bdc')
sorted_list.add('bc')
sorted_list.add('aBc')

print(sorted_list)