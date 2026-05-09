---
course: "CSC369"
title: "CSC369 - Notes"
tags: [undergrad, notes]
---

Don't be bad
Use gdb, make sure it compiles
Operating Systems: 3 easy pieces by Remzi / Andrea Arpaci-Dusseau
Modern OS by Andrew Tannenbaum

OS protects process from murdering each other, sometimes poorly
Also does:
- Synchronization
- Scheduling
- etc

OS is an abstract of Hardware, which provides communication, protection, security, and authentication.
Convient for users and efficient use of resources, often oppose each other
OS is a virtual machine, resource allocator and control program

Storage Hierachy
CPU has L1 cache <-> L2, L3 cache <-> Main Memory (RAM) <-> Disk (Persistent)
Caches are managed by hardware

Virtualization, represent physical resource as more general form, making things easy for programs
Concurrency, coordinate activities
Persistence, data that needs to survive crashes and failures

OS: for convenience and efficiency

File Systems provide long term storage past power cuts
Stores large amounts of information which survives past termination that multiple processes are able to access
User View: logical organization

Creating files: Find space in file system, add entry to directory (maps file name to location and attributes)
Write, Read, Modify, Delete, Truncate, Append

Sequential Access: read bytes one at a time
Direct Access: random access given block/byte number

Databases have more sophisticated methods
Record access: fixed or variable length
Indexed access

Directories have logical structure to FS
Users get to organize files
FS gets a convenient naming interface (seperates logical file organization from physical organization, also keeps data about files)

Directory is information and metadata about what is in the directory
Unordered until sorted by directory reader
Directories are also files

FS are acyclic graphs that allow files to belong into more than 1 directory

Directory Data Structure:
List: simple, requires linear search
Hash Table: takes up space but faster

File Links
Soft Links (Symbolic Links): directory entry refers to the file that holds the true path to the linked file. type Link so we can go lookup directory and go to it.
Hard link: directory entry identical to the first. Exist for convience.

If we delete a hard link and others exists, those are not affected. When deleting things soft linked, it breaks and doesn't read whatever new memory is there. Also we can give different permissions on soft links.

./ and ../ are hard links, created everytime creating a new link.


## Tut 1

Modular code

Pointers
Every variable has address accessed with &
Pointers store memory addresses
Values dereferenced with *

int x = 42;
int *x_ptr = &x;
int *heap_ptr = (int *) malloc(sizeof(int));
int y = *x_ptr;

NULL is 0 value for addresses
Good idea to init pointers to NULL
- Including fields of structures
- Check pointers for NULL before dereference
Also used as a error value

Memory is:
OS
Stack (grows down)
Heap (grows up)
.data
.txt
NULL (at 0)

C can only return 1 value (can be struct)
Passing variables to Functions are actually copies of values, have to use pointers to change variables outside function stack

Arrays can be represented as a pointer to the start of the array (we know it ends with the null pointer)
If x is array, we have x[5] == *(x+5)

Structs keep multiple variables in a single package
With struct variable, use "." to get inner variables
With struct pointer, use "->" to get inner variables

Malloc allocates memory from heap
Only usable in user level coding, use "kmalloc" which has better permissions in kernel based programming
Heap needs deallocs with free()

Seg Faults: dont do them

Function Pointers
int (*func_alias)(int input) = func_name;
func_alias(input_2);

Bit Manipulation
AND &
OR |
NOT ~
XOR ^

<< Left Shift not circular (anything at the end goes away)
>> Right Shift Arithematic (sign bit stays the same)
>> Right Shift Logical (sign bit thrown away)

File systems define a block size (4kb)
Superblock determines location of root directory, always at a well known location, often replicated around disk for reliability, includes other metadata
Free map determins which blocks are free (1 bit per block on disk): stored on disk, cached in memory for performance

How to find file?
Contiguous allocation: all blocks next to each other
- External Fragmentation: Adding and deleting files creates spaces of free blocks that sometimes can no longer be used as all files are larger than it. External because the wasted space is outside of the files.

Linked: all blocks hold pointer to next block
- FAT (File Allocation Table) holds links in it

Indexed structure: index block contains pointers to blocks
Unix inodes: implement an indexed structure for files.
All file metadata stored in an inode, directory entries map file names to inodes
Stores pointers to file as well as other metadata
Ext2 Linux file system inodes are 128 bytes
First 12 pointers are direct data pointers
Pointer 12 is a single indirect pointer (points to another list of pointers to files)
Pointer 13 is a double indirect pointer (points to another list of pointers to another list of pointers to files)
Pointer 14 is a triple indirect pointer (points to another list of pointers to another list of pointers to another list of pointers to files)

Accessing first few blocks of files is fast (1 disk check), and more to the end (4 disk check)
All these inodes are fixed size and are stored in an array together (superblock contains the pointers to these inodes)
Inodes are getting too small for our new large ass files

Very Simple File System (VSFS)
Some structure to it to find files and organize
Start with Raw Disk
Block size: 4KB
Total size: 256KB
Number of blocks: 64

Most of it (last part) is storing data values
Then Inodes in ext2 inodes with size 128B (a lot are useless for a1 so no need to include)
Need 2 data blocks of inodes to hold the 64 files (of which 1 needs to be the directory)
Then theres A Bitmap (DB) which has 1 bit for each data block (1 is in use, 0 is free)
Need 2, 1 for Inodes, 1 for Data Blocks
Then at the very start, we have the superblock, defines what type of FS it is, how many inodes and datablocks, where inode table starts

When mounting a file system, we first read the superblock, and identifies its type and other parameters

Read file with inode 30
Inode table is at Block 3 (12 KiB), inode size is 128B
Address is 12KiB + 30*128B = 16,128B

With the 4KiB and the indirect file blocks, we can get up to about 4TiB
This is unbalanced since most files are small, and accessed sequentially
Also directories are typically small

Extent Based
An extent is a disk pointer plus a length (# of blocks), i.e. it allocates a few blocks in a row
So we only need a pointer to each extent
Less flexible than pointer based (External Frag)
Uses smaller metadata and file allocation is more compact
Used in ext4, NTFS

Link-Based
Easily access later blocks of files
Used in FAT

To open "/one/two/three", we need:
Master lock for location inode /
Directory block for /, search for one
Inode block containing inode one
Keep going

We want open so we don't need to do all this every time
File descriptor contains all the data we are caching and other data about the open file (position, etc.)

Block size defined as a macro is ext2.h
MBR(Master Boot Record): holds startup information in first block
Next block is Super Block

dd creates disk images, arguments are if(input file), of(output file), bs(block size), count(# of blocks)
if is usually /dev/zero while gives endless zeros

This separates the raw disk into block sizes, but w/o a file system yet

Making File System
mke2fs -N #inodes disk_name.img

Can mount onto own disk to make changes using cd, ls, mkdir, etc.

mmap: takes disk file, puts it inside a special place in memory to read and write from
This place is inbetween the heap and stack (memory map region)
Makes memory access faster, normally we need to do open, seek, read which takes extra overhead resources (moving from user land to kernel land to do system calls)
mmap allows us to index the memory, so we skip 2 memory calls per index

Block Group Descriptor Table
Each disk has multiple block groups, which each have their own superblocks, inodes, etc.
Each has a copy of superblock and Block Group Descriptor tables are copied for redundancies

A1
# of Inodes is parameter
Size of disk is parameter
First block can be superblock
No need for boot block
Blocks are 4 bytes
No block groups
Add fields and structs needed to header file

MAGNETS
Floopy Disks
Optical Disks: CD-RW, CD-R
Flash memory: SSD

HDD is Magnetic Fixed Drive
Uses read write arms
Data stored on rings of a stack of platters
Platters have top and bottom data, so each needs 2 RW arms

Performance depernts on seeking: moving the arm to the right place
and rotational latency for moving data to arm

Track Skew: consider the time it takes to move arm around, place file segments accordingly

Cache: Track Buffer
Small memory chip
Aware of disk geometry

Disks can have broken sectors, can make mistakes since mechanical
OS hides this mess from higher levels

xxD -c 4 emptydisk.img

If we have a fuckton of spaces, which one do we use first

Disk Scheduling
FCFS (First come first serve) Do it in order
SSTF (Shortest Seek Time First) Greedy in seek time
SCAN (Elevator) Serves in 1 direction until done, then reverse
C-SCAN Only 1 direction

Cylinder Groups
Partition disk into groups of cylinders
File blocks are all in the same cylinder group
Same directory files also hopefully in same group
Inodes as well in the same group
Able to minimize the time to seek for each lookup

When allocating a large file, break inot large chunks and allocate from different cylinders
Leave about 10% in each group for adding new files in the same cylinder

Using small blocks limits max size of files
Using larger ones causes internal fragmentation (when lots of files smaller than the size of a block)

FFS also solves media failures (if disk gets corrupted at some points) by duplicating super blocks
And also takes into account the characteristics of devices

NTFS by Microsoft
Eliminated fixed size short names
Implement a more through permissions scheme
Better performance
Larger file support
Added compression, encryption, and types
Also more flexible for future needs

Master File Table (MFT)
Contains records which have metadata for files, and extent based block indexing
If we need more extents, then more are added
For small directories, it is embedded into the MFT, and for larger ones, links to B+ trees

Reliability and Write Optimizations
If power dies, need to be able to reread the OS without breaking

Do nothing approach:
Do everything in a good order where we minimize data loss
Not that bad since crashes don't happen often
When it does run a program that scans FS and restores consistency
fsck: all data blocks must be pointed to by inodes and in the bitmap
Inodes must be in some directory
Inode link count must match directory entries
Cannot detect if data block has been written

Check other superblock if suspected corruption
Free blocks: includes indirect blocks used by inodes and build bitmap
Check inode state for possible corruption
Verify links count
Shoves inodes that dont match into the lost+found directory

Cannot do anything about lost data, also is very very slow for large disks

Other approach:
Treat each file system op as a transaction and revert it if incomplete (journaling)
Make todo list, do todo list, check off todo list
Implemented in ext3 FS, journal can be a regular file, or as a journal inode
Each entry is a TxBegin, updates inodes, bitmaps, blocks then TxEnd

If it crashes after writing transaction, redo the journal
If it crashes after the block writing, redo the journal
If it crashes after ending the journal, nothing needs to be done (except to redo the journal)

An issue arises if internal scheduling writes the entry blocks in different order
Solution: write all except TxEnd to disk, write to disk, add TxEnd
Recovery: go to journal, check the ones that are not finished and redo or throw out
usually uses circular buffer
Also uses lots of space: solved by only writing metadata to journal so we don't have to write everything twice

RAID Redundant Array of Independent Disks
Different disks
Data duplicated and spread across multiple disks
Parity Information: XOR each bit from 2 drives and store checksum on 3rd disk
RAID 0: no redundancy, blocks split across disks
RAID 1: direct mirror, each disk has all blocks
RAID 5: Block level striping, each file has 1 block across each disk, last 1 has a parity block and can be used to recover data if we only lose 1 disk

SSD: Same amount of time to read any block on the disk.
Unit of reading and writing is 1 page
Cant overwrite without erase
Pages are 4kb, data is erased in blocks of >= 128 pages

Process is a way to do something, a running program
What data do we need to keep track of about a process?
The executable version of the program, process id, program counter, file descriptors, parent process id

Linux Process Control Block
State (-1 unrunnable, 0 runnable, >0 stopped)
Exit code, exit signals
Files struct

Process Life Cycle
fork creates new processes, which become ready to run (creates new process control block)
Processes block if its waiting for input or like sleep

Keeping track of processes
Creating process: new PCB, user address space structure, allocate memory (fork is system call so it goes to kernel mode)
Load Executable: Init start state, change state to "Ready" (Both are put into the ready queue and OS decides who goes first)
Dispatch process: set state to "Running"
context switch, change CPU to another process by saving the state of the old one, and loading the saved state for the new process
process calls yield() sys call (voluntarily)
Process makes other syscall and is blocked
Timer interrupts handler decides to switch processes (is a kernel mode call so we have the oppurtunity to switch)

Context Switch
Process A -> Timer Interrupt, save user-regs(A) to k-stack(A), move to kernel mode, jump to trap handler (has to be kernel stack so user level cant fuck with it, have kernel mode so we can do priveliged instructions like shutdown and we don't want users to be able to do that)
-> Handle trap, call switch(), save k-regs(A) to proc-struct(A), restore k-regs(B) from proc struct, switch to k-stack(B), return from trap into B
-> restore user-regs(B) from k-stack(B), change mode to PC, jmp to B's PC
-> Process B

Function Call is user interface to system
they are also somewhat similar to a context switch from calling function to the new function

Interrupts caused by hard or software
Signal errors or requests for OS intervention
CPU jumpts to interrupt handler
Goes to kernel mode:
- Hardware interrupt: timer, seg fault, divide by 0
- Software trap: syscall
Kernel to User: after its done, it sets back up the registers and jumps back to the normal mode

Priveleged instructions
Access IO, manimulate memory management, configure various mode its, call halt. Enforced by CPU hardware itself
Kernel must verify args passed to it: any write call has to have an address accessible to the caller

Sys call dispatch
- Assigns each system call a number
- Kernel inits a mapping (Interrupt Descriptor Table) for these numbers to functions
- what, something looks up another function in the sys call table and then does it

Sys calls: fork, write, sbrk, mmap
Not: strcpy, printf, malloc

Process Communication
Signals, pipes, socks, files
What if memory was share, no overhead
shmget() allocate shared memory
shmat() map shared memory to local address
mmap() is also shared memory

Calling fork() after a shmat is way to share memory between 2 processes

Parallel Programs
From processes to threads
Threads have TIDs
Map to the same address space and code in a multi threaded program
Can switch between them using context switches
Something chooses next process to run, can break threads at any point of the program

Mutual Exclusion
if 1 thread is executing in the crtitical section at a time

Progress
If no thread is in the critical section, and other threads want CS, only threads trying to get into CS can influence choice of next thread in CS

Starvation
Thread that never manages to get the resource, want to limit the number of times other threads can enter the CS befroe this thread gets access

ohmygid

Lock has acquire and release
Cannot acquire a lock that has already been acquired
Spin Lock uses busy waiting, thread continually executes while loop in acquire(), consumes CPU cycles

Sleep locks put thread to sleep instead

Higher level abstractions
Locks are very good for critical sections

Condition Variables
Used for waiting a condition to be true
conditoins can be any bool

Semaphores
Simple but not always the right abstractions, good for some race conditions

Monitors, high level in java

Condition Vars encapsulates pattern of release mutex, sleep, re-acquire mutex
Operations are
cv_wait: releases lock, waits and reacquire lock before return
cv_signal: wake 1 enqueued thread
cv_broadcast: wakes all enqueued threads

Always used in conjunction with threads

General usage
lock_acquire(lock)
while (not cond) {
- cv_wait() // Want to release the lock so other things can do stuff until cond is true
}
...
cv_signal() or cv_broadcast
lock_release(lock)

Producer adds to buf
Consumer removes from buf

Pipes: 1 lock for accessing the buffer, which is the only shared structure
2 Conditions for empty buf and full buf
Condition vars, wait releases the lock and waits until broadcast/signal and then reacquires the lock
broadcast/signal tells others the condition is met and releases the lock

Semaphore
ADTs that provide synchronization
2 ops, wait(decrement) and signal(increment)
Semaphores have numeric value
Wait waits until sem > 0, and then decrements sem
Signal just increments sem
Semaphore value represents # of threads that can pass through wait until it blocks
Cannot inspect the value of sem

Binary semaphore (w/ value 1) can be used as a lock
A lock can only be used by owner thread, semaphore can be used by all

Counting semaphore: for resources with lots of units available
Producer/Consumer: pipes, bounded buffers, threads put stuff into and out of buffer
3 semaphores: mutex (for critical section) = 1, empty = 0 (which counts the number of items in buffer), and full = N (which counts the number of free spaces in buffer)

Deadlock
Specifically resource based ones, due to our limited resources
Processes wait until its available
Resources could be held by other waiting processes

Could get into issues with hardware (disks, processors, printers), but mostly virtualized in these days
More commonly, Synch objects (locks, semaphores, monitors)

Conditions:
1. Mutual exclusion
2. Hold and Wait (holding 1 lock, waiting for another)
3. No preemption (No stealing resources)
4. Circular Wait (closed chain of processes, such that each process holds >1 resource needed by the next one)
(4 implies 2)

Dining Philosophers
Make one philospher pick up the right chopstick first

Break mutual exclusion
Use architectural structure to remove locks
Break hold and wait
trylock leads to livelock
Break no preemption
too complex
Break circular wait
best way, total ordering of locks

We could try to use graph algos to identify deadlock, expensive and how to recover?
Usual way is to selectively kill processes

Most OS use Ostrich Algo: ignore and hope it doesnt happen again

Thread Life cycle
CPU-bound: very long CPU bursts, infrequent I/O (numerical heavy MACHINE LEARNING)
I/O-bound: short CPU, frequen I/O bursts (like videos or something we get from desk)

Scheduling should be fair and not starve any, and balanced in that all parts of the system is busy
Batch System(supercomputers, banks, etc): thoughput - maximize job completed per hour, minimize wait time, and keep CPU busy

Interactive systems: want to reduce respond time (receiving request and start producing output)
Real-time systems: minimize deadlines
Short-term scheduler: happens frequently, needs to dispatch and be efficient
Long-term scheduler: decided ready or suspended scheduler
Medium-term: if lots of jobs but running out of memory, suspend some to allocate

Anytime the clck interrupts or we switch kernel/user modes, our scheduler gets to pick the next process
FCFS: non-preemptive, convoy effect: lots of jobs line up behind a slow job
SJF: choose process with shortest expected processing time (programmer estimate, history), optimal w.r.t. average wait time
Round robin: pre-emptive, ready queue is circular, need to make sure context switch is not too significant

Multi Level Queue Scheduling
Need multiple ready queues with each process on only 1 queue
Threads permanently assigned to queue (with permanent job class, priority, etc.)
Each queue can schedule differently, and is usually priority based (how do we decide this priority)
Adds nother level of scheduling decides which queue is next

Feedback scheduling
Adjust criteria for thread based on past history
Boost prio of old threads
Prefer threads that do not use full quantum
boost prio following I/O
adjust to expected next CPU burst

Multilevel Feedback Queue
Number of distincts, each one is different prio level, each with multiple ready jobs
Always run in highest prio queue
Jobs start in the highest prio queue and get reduced if using up full quantum, otherwise stays at same prio

Priority Inversion
Lower prio thread grabs lock, higher prio thread wants lock, high prio always runs and low never does

PAthfinder had I/O bus shared by threads and synched by mutex
3 threads, low prio weather data
medium prio communications task (doesn't use I/O)
high priority bus management task

higher can preempt a lower prio
Watchdog timer to reset whole system if notices a thread hasn't run recently

low gets mutex, med preempts, high preempts wants semaphore
med gets to run, low gets to run, then high gets to run
High takes too long to get lock so watchdog resets it

solution is to increase priority of thread holding semaphore to the priority of the thread requesting the semaphore
Allows the low prio to pre-empt the medium prio

This isn't a general solution tho

poll polls message queues, each has its own condition variable to wait on an event to occur (any event)

Memory Hierarchy
Registers
L1 cache
L2 cache
DRAM
Disk
Closer to CPU is faster

VIRT: Virtual memory for process
RES: Resident memory (how much physical memory the process is using)
SHR: Shared memory

Virtualizing Memory
Transparency, processes don't need to know about the memory, just looks like physical to them
Efficiency, programs shouldn't run much slower, and shouldn't take up much extra space
Protection, programs shouldn't be able to fuck with each other

Transparency, give each process its own abstract view of memory (contoguous, simple)
Decouple data layout from physical layout
Separate in order to simplify things and
How do we place into physical?

Fixed partitions? internal fragmentation and max size of process memory (programmer needs to manage it)
Variable partitions? increasing sizes of paritions, fix program memory into smallest parition it can fit in
Dynamic parititioning? External fragmentation
No idea how large a process memory will get, and how do we share data between processes

Heuristics for choosing which partition to put process into
Best-fit:
Quick-fit:
Worst-fit:
First-fit:

Relocation: might need to move memory around (needs address translation)
Protection: dont fuck with other threads

Address Binding:
Program binary loaded into process address space (space for code and data)
Addresses in program must be translated to physical addresses
Address translation is variable names to logical adress to physical addresses

Where to do binding?
Could do during load, but lot of work and cannot move after
Usually do during execution, translate on the fly (gives us most flexibility)

For contiguous memory, we only need 2 hardware registers ("base" and "limit", just like 1 extent)
In any case, this leads to either internal/external fragmentation

Paging
Partition memory into equal, fixed-size chunks, called pages
Overlay the useful chunks (code, heap, stack) in another layer of abstraction
Also split up physical disk into page as well

Pages stored in page table
Virtual address is page number and an offset (if we want to address a specific offset byte in the page)
Need 12 bits to give you a bit for each of the 4096 bytes
Go to page table to get page frame, use the offset, and then we can index it in physical address

