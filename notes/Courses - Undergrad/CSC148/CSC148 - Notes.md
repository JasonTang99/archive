---
course: "CSC148"
title: "CSC148 - Notes"
tags: [undergrad, notes]
---

## CSC148 Notes

Recursive - Algorithms

Data structures - data

Program efficiency - analysis making choices

---

## Midterm 2

1.  A\)

This would try to call count on None, which would raise an error since count only works for lists and empty lists, not for None

total = 0

for linky in linked\_lists:

if linky is not None:

total +=linky.count(item)

return linky

B\)

Doesn't work if there is one node with a empty next

Since previous would be None and calling None.next would result in an error

previous = None

current = self.\_first

while current is not None and current.next is not None:

> previous = current
>
> current = current.next

If previous is not None:

Current = None

Elif current is not None:

> previous.next = current.next

C\)

7

3

4 2

5 9 8 1

D\)

4

2 6

1 3 5 7

No, because the root needs to be the median of the group, or else its impossible for

$$left < root < right$$

E\)

Let this be the linked list:

$$\left\lbrack \left\lbrack 1,\ 1 \right\rbrack,\ \left\lbrack 1,\ 1 \right\rbrack \right\rbrack$$

Run this and it would return 1 rather than the expected 4

count = 0

if isinstance(obj, int):

if obj \> 0:

> count += 1

else:

for lst\_i in obj:

> count += count\_pos(lst\_i)

return count

2\.

def merge\_pairs(self):

\"\"\"Merge each consecutive pair of elements in this list, replacing the two values

with their sum.

If there is an odd number of elements in this list, leave the final element unchanged.

Precondition: each item in this list is an int.

\@type self: LinkedList

\@rtype: None

\>\>\> linky = LinkedList(\[1, 2, 30, 40, 5, 6, 7\])

\>\>\> str(linky)

\'\[1 -\> 2 -\> 30 -\> 40 -\> 5 -\> 6 -\> 7\]\'

\>\>\> linky.merge\_pairs()

\>\>\> str(linky)

\'\[3 -\> 70 -\> 11 -\> 7\]\'

\"\"\"

If self is not None and self.next is not None:

Self += self.next

Self.next = self.next.next

> If self.next is not None and self.next.next is not None:
>
> Merge\_pairs(self.next)

3\.

A\)

\[17, -2, 6, -8\]

B\)

-2

5 6

-8 13

Longest chain: \[-2, 6, -8\]

3

-7 8

9

Longest chain: \[3, 8, 9\]

4

Longest chain: \[4\]

Recursively calculate longest chain for each subtree

If it has no subtrees return the self in a list

Compare the returned list and insert the self into the start of the longest list

If it's a tie pick the leftmost one

def longest\_path(self) -\> list:

\"\"\"Return a list of items on the longest possible path between the root

of this tree and one of its leaves.

If there is more than one path with the maximum length,

return the one that ends at the leaf that is furthest to the left.

If this tree is empty, return an empty list.

\"\"\"

If self.is\_empty():

Return \[\]

If self.\_subtrees == \[\]:

Return \[self\]

Else:

Longest = self.\_subtrees\[0\]

For tree in self.\_subtrees:

If len(tree) \> len(Longest):

Longest = tree

Longest.insert(0, self)

Return Longest