---
course: "CSC367"
title: "CSC367 - Notes"
tags: [undergrad, notes]
---

Cache Money
Stores previously accessed memory which is read and written in contiguous blocks
Cache hits fast, cache misses slow
Proc -> L1 Cache (Cache) -> L2 Cache
(outside of proc) -> L3 Cache -> Memory

Temporal locality: Reuse data already in cache
Spatial locality: Operate on data stored close to each other in memory and can be brought into cache together

MatMult
Each elem is a double and 8 bytes
Matrix is 4K x 4K
Cache line size is 64B, so 8 bytes fit into a cache line
Cache is 256KB, so can hold 32K elements (256K/(4K * 8)) = 8 what?

Cold and Warm starts
Cold cache needs to read from memory
Warm cache already has some data in memory

False sharing in Multicores
If a cache line is loaded by multiple cores, and is modified, then it must update main memory to stay coherent.

SIMD (Single Instruction, Multiple Data)
Apply same operation to vectors of data rather than single data points
On intel, anything that fits into 16 bytes (4 floats, 2 doubles, 16 bytes)
Need to be contiguous in mem and aligned

Parallelism and Granularity
Communication between tasks might not be needed (ideal)
Coarse-grained (small number of large tasks)
Fine-grained (large number of small tasks)

CG Lots of comp performed before communication is needed, FG is opposite

Max degree of concurrency: max number of tasks that can run simultaneously
Avg degree of concurrency: avg number of tasks that are run during program execution

With increasing granularity: Max goes up, Avg goes up as well

Tasks might also have different compute costs (some tasks are more expensive), so we weight the nodes
For average, we take the sum of each concurrent set and divide by sum of maxs in rows (this is the limiting factor where we need the max node to run)

Critical Path
Longest path between pair of start and finish nodes. Length is the sum of node weights along path

Average Degree = total work / critical path length
Shorter critical path = more concurrency

More granularity not always good, dependency is introduced sometimes

Task interactions: may share data via these
Read-only interactions: tasks read data shared by other tasks (no consistency issues)
Read-write interactions: can only read after another writes, has overhead due to fixing false sharing (cache invalidations). These interactions should be kept on the same processor

Mapping tasks to processes
When combining tasks of different processors, use one of the previous ones (assumes when tasks are done the processors are free). Also dont need to more as much data

Task Size and Balance
Size of data in tasks, how much data each task processes
affects performance if task data must be moved to another processor
Input data and Output data does this

Recursive decomposition
Useful for divide and conquer problems, since subproblems can be solved concurrently

Data decomposition
Partition data on which comps are done, exploit concurrency on ops with large data
Can be done on both input and output data, each induces a partitioning of the others

Jan 29
why not just randomly map tasks to processors? Coz theres overhead
load imbalance (cpu1 runs for 1 hours while cpu2 runs for 1 min)
Inter-process comms: synchronization and data sharing

want to minimize overheads of task execution
Balance: minimize idle time
Interactions: Minimize communication time
Conflicting since to do task 2 optimally, only use 1 processor
To optimize 1, break down tasks fine grained. Lot more synch interactions needed

Static Mapping
assigns tasks to processes prior to execution
requires konwledge of task sizes and data sizes, interactions, etc.
based on data or task partitioning
can also base on hierarchical maps
Difficult for optimal, NP-complete, uses heuristics instead

DATA
for arrays and graphs
data partitioning induces decomposition
Array mapping: tasks on chunks of data (dense, not sparse)
Graph mapping: more complex, generally sparse (adjacency matrix) and irregular

TASK
good when task dependency graph is static, with known size tasks
Optimal mapping is NP complete, use heuristics for approx solution

Hierarchical
based on task dependency graph but may be imbalanced (i.e. less work at leaves, but more work at roots)
if tasks are too large, decompose into subtasks

Dynamic Mapping
assigns during execution, better for unknown task sizes.
If processor done, give it another task
if large data and large overhead for movement, static might be better
runtime overhead as well
keeps tasks in pool of tasks, assigns as processes become idle
tasks might get added to the pool

Maximize data locality
Want to minimize volume of interaction overhead (i.e. nonlocal data access)
use local data to store intermediate results.

Want to minimize frequency of interactions
use large chunks of shared data (why 2 rows over 1 row, coz cache line loading)

Minimize contention and hotspots
Trying to access 1 variable from each process is a hotspot
decentralize shared data. Eliminates points of contention

Overlap comps with interacts
processes waiting for shared data can do useful stuff
init interaction earlier, so its ready when needed, and grab more tasks in advance
Hard to do in shared memory, but applies more to GPU

Replicate data/comps
might be useful to replicate shared data on each process, useful if read-only
Increases overall mem usage, if read-write, overhead of reloading might overdo it

Feb 1
Data Parallel: static and uniform data partitioning

Static mapping
same operations on data parallelism (split MM into rows)
Strategies: locality preserving decomp, and overlap computation with interaction
Scales well with problem size (terms of data) and by adding more processes

Task graph: needs Task dependency graph to increase locality and decrease interaction
Recursive/graph-based data partitioning
Static or dynamic mapping
Want to keep tasks as independent as possible
Easier for shared address space vs distributed address space, due to overhead of communication

MM has n vertices (one for each row) and 0 edges, since no dependencies between tasks

Work pool model
Tasks taken by processes from a common pool
Decomp depends on problem, can be static or dynamic
Mapping is dynamic at runtime
Reduce interactions by adjusting granularity, since high contention to access the work pool

Manager worker model
Master generates work and distributes it to slaves
decomp depends on problem
Mapping is usually dynamic

Overhead in parallel programs
N processors does not mean N-fold gain
OVerheads of communication, idling and excess computation

Performance metrics
Execution time: time the slowest processor takes
Total Parallel overhead: time spent by all processes minus best known sequential time
Speedup: Serial execution time / Parallel Execution time. Ideal speedup is linear in number of processes p, but can be superlinear, due to single processor disadvantage (i.e. not enough memory) can also be because some programs do less computations compared to serial, i.e. find missing item, the parallel runs faster coz more searchers

Old Time: T = T1 + T2
T1 is unenhancable by parallel, T2 is enhancable
New time: T' = T1' + T2' = T1 + T2' <= T1 + T2 = T
Speedup = T/T'

Amdahl's law
Suppose T = T1 + T2 = 1
T1 is the fraction of work done sequentially, T2 is parallelizable
p is number of processors
Speedup(p) = T/T' <= 1 / (T1 + (1 - T1)/p) <= 1/T1
i.e. even if parallel part is instant, we are still limited in speedup by T1

Upper and Lower bounds on Speedup(p): 1 and 1/T1

Efficiency: Fraction of time processes doing useful work
E = S / p
Ideal Efficiency = 1 (linear speedup)
Range of E: 0 to 1

Speedup does not scale linearly forever, eventually it get bounded by Amdahl's law

Misleading
Use different bit sizes for baseline and parallel
Use bad algo/implementation for baseline
Don't report it at all

POSIX
pthread_create all of em, then pthread_join
Barrier object: Threads wait till all other threads reach barrier as well

POSIX Threads are based on OS features
Cons: overhead of thread creation is high, race bugs could happen only sometimes, hard to catch, daedlocks are easier, and also only happen sometimes

OpenMP is used today as an easier alternative
Allows programmers to separate a program into serial and parallel regions
Hides stack management, provides fewer and higher level synchronization constructs
Cons: does not parallelize automatically, give us certain speedup, save us from data races

Execution
Fork: creates a group of worker blocks, everything in a parallel block is executed by every thread, and then are synced up in a
Join: back into master thread

All these threads share the same address space, but OpenMP gives ability to declare private vars

#pragma compiler directives:
// Serial code
#pragma omp directivename [clause list]
{
// Parallel code
}

i.e. tells complier that this region should be assigned to parallel block

requires #include <omp.h>

Conditional Parallelism "if" clause
makes threads only if condition is true, e.g. only parallelize if more than 100x100 matrix in size

Degree of concurrency: num_threads(n) defines number of threades spawned

private/firstprivate/shared clauses: obscure variables, i.e. shared or not
Shared: all threads use same memory
Private: local variables
Firstprivate: like private, but the value of each copy is initialized to the value prior to the parallel directive (this is because private variables are initialized to be random at the start of the parallel)

Can specify default state with default(...)
By default, variables within parallel are private, and outside are shared (exception are some index counters)

Reduction clause: specify operation like + and a shared var like "sum", then just to sum += whatever and it does it for you (i.e. makes a private copy and adds them all up afterwards)

for loop clause
Requires for loop right after clause

Static Scheduling
Splits iterations into chunk sizes and assigned to threads round robin

Dynamic Scheduling
Splits iterations into chunks (if no chunksize then defaults to 1 iteration)
Assigns new chunks only when idle, exactly the work pool model

Guided Scheduling
Imagine 1000 iters and chunk size 50 (20 chunks)
With 16 threads, we get 12 threads doing 1 chunk each and 4 threads getting 2 chunks each
Guided idea: chunks get smaller and smaller, if load is imbalanced
Parameter specifies minimum chunk size to use (default 1)

Runtime Scheduling
Scheduling decision made during runtime, env var OMP_SCHEDULE determines class and chunksize

Restrictions on for directive
must be int and int assignment, <,>,<=,>= expression and integer increments
Also no break or returns in the middle

If there is no need to wait for the results of 1 for loop, we can use nowait on the for directive to continue to next forloops async

Completely divergent tasks
use sections directives
Every section corresponds to a task
Depends on number of tasks and threads, each task get >= 1 thread, each thread gets >= 1 tasks

also tasks directive but that one does not have an implicit barrier at the end


Merging directives
Parallel directive needed to spawn threads, need for for directives or sections

Nested Parallelism
Parallelize outer loop and then for inner loop


Barrier Directive
All threads stop and wait for each other
both "for" and "sections" have implicit barrier at end unless "nowait"

Single Directive
When a task must be executed by only one thread
One thread goes into the region and all other threads wait (i.e. implicit barrier unless nowait)

Master Directive
Single directive but only the master thread does it. no implicit barrier

Critical Directive
Only 1 thread runs it at a time
Performance expensive

Atomic constructs
If critical section is update to 1 mem location, then we can use atomic instead
Only simple operations allowed, but not as expensive as critical

Best to use local variable to do all work, then combine n local vars together at the end with atomic or critical or Reduction


Message Passing
Parallel multi computer from lots of nodes
Data partitioned across nodes but computation done collectively
Allows us to scale out rather than scale up
Harder to program with tho

Logical view: process is a separate entity with own memory, all run same program, and cannot access each others memory aside from using explicit messages
distributed address space

Physical view: could be shared or distributed memory
Can be simulated on different processors memory spaces

MPI simulates a distributed environment in every clause

MPI vs OpenMP
process compute independently and rarely exchange interactions
Need to structure program to account for message passing as communication
Maximize data locality and minimize transfers

MPI Primitives
send, recieve
blocking/nonblocking versions: only return from send when recieved, for certain situations

Blocking non-buffered send/recv
does not return until recv is done (i.e. once ack is sent)
Non-buffered means idling overheads, since i/o is slow
Idling order determines how much idling there is
Deadlocks can also occur
different processes should have different orders of send/recieve

Hardware support
Asynch message transfers
Network does the send recieve for us

Blocking, buffered send/recv
sender sends data into network buffer and returns
reciver stored this data into buffer and waits until the recv is called

w/o hardware support, once sender sends, interrupt receiver and deposits data into buffer, then is finally loaded once recv is called

Less idling, only recv idles

Issues: finite buffers
Deadlocks still possible, both are waiting for recvs

Non-blocking
User responsible that data not changed until safe
check-status indicates if previous transfer still in progress
Can be buffered or non-buffered
Allows us to continue working
Minimal overhead

March 10
MPI Send/Recv
blocking and maybe deadlock
could solve by making mpi send buffered

Lets say a cycle of sends and recieves, creates a chain of deadlocks waiting on recv
How to make this implementation safe?
Make some processors recieve first, and others send first, i.e. heterogenuous processors
Even/odd id split would work

MPI send/recv
Made a command for this common pattern
Must be disjoint processors, otherwise, need sendrecv_replace function, which sends the data in the buffer, and then overwrite that buffer with the recieved data

Isend/Irecv
returns before data is taken/put out/into the buffer
Nonblocking with hardware support, or nonblocking with buffer can work with this
Issue is might overwrite buffer
MPI test/wait to determine if a non-blocking op is done
Only check it once we need it

Collective Operations
Barrier, Broadcast, Reduction, Prefix sum, Scatter, Gather, All to All

Barrier might lead to deadlock if not used properly, i.e. only some processors barrier and others just keep going
Barrier does not wait for non-blocking ops, i.e. we need to use MPI wait/test

Broadcast: 1 to all. Dont need a MPI Recv on other processors. Needs a Bcast on other ones? unsure

MPI Allreduce
reduces and all processors get the result in their buff







