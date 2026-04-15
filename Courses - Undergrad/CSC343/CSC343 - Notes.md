---
course: "CSC343"
title: "CSC343 - Notes"
tags: [undergrad, notes]
---

Relations

Cartesian Product of domains A and B
A: (1,2,3)
B: (a,b,c)
AxB = [(1,a), ..., (3,c)]
Cardinality of cartesian product is len(A)*len(B)

Let R={(1,a), (3,a)} is a relation on AxB
Schema: defines structure of relation and constraints
Incstance of a relation is the particular data

Arribute is column
Tuple is row
Arity is number of attributes

Relation is a set of tuples so no duplicates
Another relation called bags that generalize sets that allows duplicates

Database Schema: set of relation schemas
Database Instance: set of relation instances

If we have constraint: there does not exist tuples t1 t2 such that t1.name == t2.name and t1.home == t2.home
So this means (name, home) is unique identifier for all tuples, this is known as the Superkey

Keys
Minimal superkey, usually underlined
Can a relation have more than 1 key? Yes

All databases are glorified json files

Foreign Key is a key in different relation

R[A] means all tuples from relation R but only the columns A
\pi_X (R) is the proper notation for this projection of relation R onto attributes X (remove duplicates)

Cartesian Product
Wow i wonder what it is
Size is Size(Set 1) x Size(Set 2)

Natural Join (symbol is bowtie)
Cartesian Product where only tuples left are ones with the same value in a certain field (usually keys)
Commutative and Associative

Renaming columns is \rho_{original -> new}

sID of students who got 100's at least twice
pi_{sID} (rho_{T1} Took \join_{T1.sID = T2.sID and T1.oID < T2.oID and T1.grade=100 and T2.grade=100} rho_{T2} Took)
We need oID < oID cause otherwise results would appear twice

To get exactly twice, we need to use set theory to get set subtraction of at least 3 times 100 minus our original result
To get at most twice, we need subtract students in Thrice or more from the total set of sIDs

Division

Courses of all courses that have been taught in every term when csc448 was taught
\pi_{dept, cNum} (

\rho_{T1} \pi_{dept, cNum, term} Offering
-
\rho_{T2} \pi_{dept, cNum, term} Offering \join \pi_{term} (\sigma_{dept=csc, cNum=448} Offering)

)

Terms448 = \pi_{terms} \sigma_{dept=csc, cNum=448} Offering
AllCourses = \pi_{dept, cNum, term} Offering
PossibleTaughtIn448Term = \select_{AllCourses.term = Terms448.term} AllCourses \product Terms448
MissedA448Term = PossibleTaughtIn448Term - Terms448 (courses that never occured)
pi_{dept, cNum} AllCourses - pi_{dept, cNum} MissedA448Term

Names of all students who have taken every course Gries has taught (but not necessarily with gries

Integrity Constraints: A relational algebra expression is empty set

Courses at 400 level cannot count for breadth
\sigma_{cNum<500 and cNum>=400 and breadth=True} Course = empty set

CSC490 can only be offered at the same term as CSC454
\pi_{term} \sigma{dept=csc, cNum=490} Offering - \pi_{term} \sigma_{dept=csc, cNum=454} Offering = empty set


SELECT sid, min(grade)
FROM
(
- SELECT sID
- FROM Took
- WHERE avg(grade) > 80
)
JOIN Took ON sID


SELECT sID, min(grade), avg(grade)
FROM Took
GROUP BY sID
HAVING avg(grade) > 80

sID, surname and avg grade for students that have taken at least 10 courses
Uses tables Students and Took

SELECT sID, surname, avg(grade)
FROM Students JOIN Took ON sID
GROUP BY sID
HAVING count(grade) >= 10

row appears in R n times and in S m times
How many times does it appear in R union S? n + m
R intersect S? min(n, m)
R - S? n - m

Subqueries


Statement Level Interface (SLI)
Embed SQL statements into code in a conventional language
Use the library and postgreql can do the thing with the urls


I am very interested in the work youre doing with [blah]
As such, I was wondering if there are any open intern positions on your team.

we can create schemas, defaults to public schema
"This schema, that table"

search_path removes need to specify schema each time
Remove schema and subspaces
drop schema [schema_name] cascade;

Table attributes have fixed types
Strings must be surrounded by single quotes
Can create domains of like unions of types

Default values are set if no entry

Keys, single gives nonnull automatically
if multikey we need to add nonnull assumption
null!=null (unknown is not equal to another unknown)

FS generalize keys
Keys: X -> R (all attributes)
FS: X -> Y (subset of all attributes)

Trivial FD: right side is subset of left side:
title, year -> title (wow)

Splitting Rules:
A -> BCD implies
A -> B, A -> C, A -> D

A-B and B-C implies A-C
Closure Test
Closure of set {A_i} is set of attributes B such that every relation that satisfies all FD's in set S also satisfies pi_i A_i -> B, denoted {A_1, A_2, ..., A_n}+
Algo: Init Y+ as Y, split rhs of FD's if necessary
While changing:
- if there is a FD LHS->RHS in S s.t. LHS is in Y+:
  - Add RHS to Y+
return Y+

Closure Test is to find closure and check if RHS is in the closure

For relation of ABCD
Violate BC -> D
ABCD
0000
0001

Are A-BC and A-B, A-C equivalent? Same, since if A are the same, then B and C must be same
Are PQ-R and P-R, Q-R equivalent?
PQRS
0000
0110
1010
1110

Are PQ-R and P-Q, Q-R equivalent?
PQRS
0000
0110
