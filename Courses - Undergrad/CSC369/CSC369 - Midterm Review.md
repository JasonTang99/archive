---
course: "CSC369"
title: "CSC369 - Midterm Review"
tags: [undergrad, exam-review]
---

OS is an abstract of Hardware, which provides communication, protection, security, and authentication.
Convient for users and efficient use of resources, often oppose each other

Provides:
Virtualization, represent physical resource as more general form, making things easy for programs
Concurrency, coordinate activities
Persistence, data that needs to survive crashes and failures

FS provides long term storage past power cuts
Stores large amounts of information which survives past termination that multiple processes are able to access
Creating files: Find space in file system, add entry to directory (maps file name to location and attributes)
Write, Read, Modify, Delete, Truncate, Append
FS are acyclic graphs that allow files to belong into more than 1 directory

Sequential Access: read bytes one at a time
Direct Access: random access given block/byte number

Databases have more sophisticated methods
Record access: fixed or variable length

Directories have logical structure to FS
Users get to organize files and FS gets a convenient naming interface (seperates logical file organization from physical organization, also keeps data about files)
Directory is information and metadata about what is in the directory
Unordered until sorted by directory reader

Directory Data Structure:
List: simple, requires linear search
Hash Table: takes up space but faster

File Links
Soft Links (Symbolic Links): directory entry refers to the file that holds the true path to the linked file. type Link so we can go lookup directory and go to it.
Hard link: directory entry identical to the first. Exist for convience.

If we delete a hard link and others exists, those are not affected. When deleting things soft linked, it breaks and doesn't read whatever new memory is there. Also we can give different permissions on soft links.
./ and ../ are hard links, created everytime creating a new link.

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

FS define a block size (4kb)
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
Master block for location inode /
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

MAGNETS
Floppy Disks
Optical Disks: CD-RW, CD-R
Flash memory: SSD

HDD is Magnetic Fixed Drive
Uses read write arms
Data stored on rings of a stack of platters
Platters have top and bottom data, so each needs 2 RW arms

Performance depends on seeking (moving the arm to the right place) and rotational latency for moving data to arm
Track Skew: consider the time it takes to move arm around, place file segments accordingly

Cache: Track Buffer
Small memory chip
Aware of disk geometry

Disks can have broken sectors, can make mistakes since mechanical
OS hides this mess from higher levels

Disk Scheduling
FCFS (First come first serve) Do it in order
SSTF (Shortest Seek Time First) Greedy in seek time
SCAN (Elevator) Serves in 1 direction until done, then reverse
C-SCAN Only 1 direction
LOOK is same as SCAN but only goes as far as the last requests
C-LOOK is the same but in 1 direction

Now usually done in disks themselves, but I/O merging is when we wait a little bit in the OS for more disk requests that we can combine together to improve efficiency

Cylinder Groups
Partition disk into groups of cylinders
File blocks, directory files and Inodes all preferably in the same cylinder group
Able to minimize the time to seek for each lookup
When allocating a large file, break into large chunks and allocate from different cylinders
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
If we need more extents, then extension records are added
For small directories, data can be embedded into the MFT, and for larger ones, links to B+ trees

Reliability and Write Optimizations
If power dies, need to be able to reread the OS without breaking

Do nothing approach:
Do everything in a good order where we minimize data loss
Not that bad since crashes don't happen often
When it does run a program that scans FS and restores consistency
fsck: all data blocks must be pointed to by inodes and in the bitmap
1. Check other superblock if suspected corruption
2. Free blocks: includes indirect blocks used by inodes and build bitmap (trust inodes over bitmap)
3. Check inode state for possible corruption (if unfixable delete inode and update bitmap)
4. Verify links count (traverse directories and count expected links, inodes with none are placed in the lost+found directory)
5. Duplicates: check if 2 inodes point to the same data (delete one if obviously bad, otherwise give each a copy)
6. Bad Blocks: blocks outside valid range (just remove pointer)
7. Directory: Check that '.' and '..' exist, and every inode in directory is allocated and linked 1 time.
Cannot do anything about lost data, also is very very slow for large disks

Other approach:
Treat each file system op as a transaction and revert it if incomplete (journaling)
Make todo list, do todo list, check off todo list
Implemented in ext3 FS, journal can be a regular file, or as a journal inode
Each entry is a TxBegin, updates inodes, bitmaps, blocks then TxEnd
Physical logging: logs exact content (could be lots of space)
Logical logging: logs a compact representation

If it crashes after writing transaction, redo the journal
If it crashes after the block writing, redo the journal
If it crashes after ending the journal, nothing needs to be done (except to redo the journal)

An issue arises if internal scheduling writes the entry blocks in different order
Solution: write all except TxEnd to disk, add TxEnd, write to disk, mark as free
Recovery: go to journal, check the ones that are not finished and redo or throw out
usually uses circular buffer
Also uses lots of space: solved by only writing metadata to journal so we don't have to write everything twice
Works by writing data first before writing metadata to journal (since the metadata doesn't reflect it even if it crashes its fine)

RAID Redundant Array of Independent Disks
Data duplicated and spread across multiple disks
Parity Information: XOR each bit from 2 drives and store checksum on 3rd disk
RAID 0: no redundancy, blocks split across disks
RAID 1: direct mirror, each disk has all blocks
RAID 5: Block level striping, each file has 1 block across each disk, last 1 has a parity block and can be used to recover data if we only lose 1 disk
A1 A2 A3 Ap
B1 B2 Bp B3
C1 Cp C2 C3
RAID 5 > 4 since it allows for parallelizing over the parity blocks, otherwise impossible to since each write needs to adjust a block in the parity disk

SSD: Same amount of time to read any block on the disk.
Unit of reading and writing is 1 page
Cant overwrite without erase
Pages are 4kb, data is erased in blocks of >= 128 pages
Blocks were out over time so need to always write to new locations and uses RAID 5 to stripe across I/O channels to multiple NAND chips


I/O Devices
When polling device to check status, we are wasting lots of CPU power.
Use interrupts to issue a request to the device, put the calling thread to sleep and context switch to another task
Once device is free, it causes a hardware interrupt which makes the CPU jump into a predetermined interrupt service routine (ISR) aka an interrupt handler
This finishes the device request and then wakes up the thread that was waiting for the I/O
But interrupts are not always the solution, sometimes devices are fast and the interrupt just adds in expensive overhead
If its a fast device, poll. If slow, interrupt. If unknown or random, poll a little while and then interrupt.
Another reason not to interrupt is causing livelock (only interrupts, never runs actual code) if there are lots of requests
Another thing we can do is coalescing, where once we get an interrupt, we wait a little bit to see if there are any more, at which point we can do the overhead only once.

When CPU needs to copy data into device, which again takes a lot of time
Solved by DMA (Direct Memory Access) which allows transfers between main memory and devices with little CPU intervention
Basically the CPU just tells the DMA where the data is, how much there is, and which device it is. Then once its copied the DMA also raises an interrupt

How do we communicate to these I/O devices?
The oldest method is I/O instructions, usually priveleged instructions that allow an OS to interact with an I/O
Second way is memory mapped I/O, where the hardware makes device registers available, just like memory locations. Then hardware routes the write reads to those addresses to the device
Need to obfuscate devices to make OS oblivious to them. Use device drivers to handle the specifices of the requests

LFS (Log-structured File System)
Buffers all updates in an in-memory segment
Once full, it is written in one long sequential transfer to an UNUSED part of the disk, optimized for RAID 4/5 systems
Never overwrites existing data
Needs to be a contiguous write, since otherwise we would need to wait for disk rotations
The buffer size depends on disk itself, specifically the positioning overhead and transfer rate
D = F/1-F x R_peak x T_pos
Our usual inodes are easy enough to find, but LFS scatters them everywhere. We need a inode map (imap) which introduce a level of indirection between inode number and the inodes. This maps inode numbers to the most recent address of the inode.
But where does the imap go? We could keep its location fixed, but that would ruin the point of LFS as it gets updated frequently. So we just append chunks of the imap next to the parts that we're updating.
This still doesn't make sense, so LFS has a fixed point on the disk called the checkpoint region (CR). Which contains pointers to the latest pieces of the imap. This is only updated periodically so it doesn't affect performance
Also the entire imap is cached in memory by LFS so we don't lose performance anywhere else either
imap also solves recursive update issue, where updating an inode would usually lead to a change to its directory, which propogates all the way up to root. But the imap indirection removes the need to solve that issue.
Garbage collection: since theres lots of old data, we need to clean up in order to utilize the LFS for a long time. To do this, it takes old segments, rewrites its live contents to another segment, and then cleans it.
To check liveness, LFS adds to each data block its inode number and its offset in a segment summary block. Basically we look at the inode, read its data, and check if its offset contains the same address as our current block.
We can decide which segments to clean by choosing cold segments (few dead, most stable) over hot segments (frequently updated).
LFS also has 2 CR's it writes to alternately, and whenever it writes to either, it puts a timestamp before and after, if it crashes then go use other CR.
If it crashes in between CR updates (~30 seconds), it can read CR to pick up where it last updated. And then can find the log end (at the time of last CR update) and do a roll forward, where it goes and tries to see if any of the next segments contain legal commands, whence it can update accordingly.







Limited Direct Execution (direct execution is just run the program on CPU)
Processes are the executable version of the program, process id, program counter, file descriptors, parent process id

Linux Process Control Block
State (-1 unrunnable, 0 runnable, >0 stopped)
Exit code, exit signals
Files struct

Process Life Cycle
fork creates new processes, which become ready to run (creates new process control block)
Processes block if its waiting for input or like sleep

fork() return child PID to parent and 0 to the child
exec() replaces current process with prog, not a new process so same PCB
exit() means process releases all resources, but not all lol. some OS data structures retain process exit state and the process itself retains the PID, turns into a zombie until the parent cleans it up.

syscall(syscall_no, args) is equivalent to its corresponding system call number, i.e. write(args)

Processes are heavier than threads and have higher overhead costs, but are safer with their own address spaces.

Keeping track of processes
Creating process: new PCB, user address space structure, allocate memory (fork is system call so it goes to kernel mode)
Load Executable: Init start state, change state to "Ready" (Both are put into the ready queue and OS decides who goes first)
Dispatch process: set state to "Running"
context switch, change CPU to another process by saving the state of the old one, and loading the saved state for the new process
process calls yield() sys call (voluntarily)
Process makes other syscall and is blocked
Timer interrupts handler decides to switch processes (is a kernel mode call so we have the oppurtunity to switch)

If the process doesn't make a yield or other syscall, it can also trap by doing something illegal like /0 or access priveleged memory
If there is a bug or infinite loop, there is no trap so the only exit is to reboot. But we can also take the CPU by force. This is what the timer interrupt does (and does so every so ms)
Either way, the decision to continue the process or switch to another is made by a scheduler in the OS.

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
System remebers all the trap numbers which correlate to specific system calls(first then the OS does is tell the hardware this on boot)
This is the first phase of LDE (Limited Direct Execution), next is the context switch mentioned above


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

0 Code Segment
1 Heap
2 |
3 v
4 ^
5 |
6 Stack
OS virtualizes memory so even if there are multiple thread stacks, a process trying to index 0 goes to its own version of 0 in the hardware
Transparency: processes should be comepletely abstracted from this virtual memory garbage. VM should be time/space efficient, and should protect processes (like the OS) from others

Thread API
pthread_create(*thread, *attr, *(*start_routine)(void*), *arg)
First is pointer to a thread, attr specifies attributes the thread might have (stack size, scheduling prio), start_routine is which function should the thread start running in, and the arg is the argument to the function
pthread_join(thread, **value_ptr)
waits for thread to finish (thread is the var pointed to by the input to create), second is the return value
pthread_mutex_lock(pthread_mutex_t *mutex)
pthread_mutex_unlock(pthread_mutex_t *mutex)
Init pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER
Can also dynamically perform it, pthread_mutex_init(&lock, NULL)
The NULL field if for attributes and uses default if NULL
pthread_mutex_destroy(mutex) to delete lock when done (only destroy unlocked locks)
pthread_mutex_un/lock(mutex) to lock/unlock mutex
should be checking errors cause they dont raise it, we need to raise it
Also trylock and timedlock, which fails if lock is held and returns after either acquiring or timing out, respectively.

Condition Variables
pthread_cond_wait(*cond, *mutex) releases input lock until condition var is signaled
Must always be used with a lock, cond also has a PTHREAD_COND_INITIALIZER
Should keep in a while loop checking condition since multiple processes can wake up and use the critical section before ours does. So it will go back to sleep if the condition is not met (waking up is a hint that something happened, not a guarantee)
To wait, we lock before and release lock after the while loop, so the only thing inside the loop is a cond_wait
To signal, make sure you have the lock, signal, then unlock
The lazy way to do this is share a variable and continuously loop until condition is met. This wastes CPU resources and is bug prone

Parallel Programs: From processes to threads
Threads have TIDs
Map to the same address space and code in a multi threaded program
Can switch between them using context switches
Something chooses next process to run, can break threads at any point of the program

Kernel threads are light and fast but not enough for fine grained concurrency
User Level threads are managed entirely by the runtime, making them small and fast (only represented by a PC< registers, stack and TCB). User level are up to 100x faster than kernel threads. But they are invisible and poorly intergrated with the OS. OS could make poor decisions about it. To solve this we need to communicate between the kernel and user level.

Mutual Exclusion: only 1 thread is executing in the crtitical section at a time
Progress: If no thread is in the critical section, and other threads want CS, only threads trying to get into CS can influence choice of next thread in CS
Starvation : Thread that never manages to get the resource, want to limit the number of times other threads can enter the CS befroe this thread gets access
Race condition: when outcome depends on the order of accesses that take place

Lock has acquire and release
Cannot acquire a lock that has already been acquired
Spin Lock uses busy waiting, thread continually executes while loop in acquire(), consumes CPU cycles.
Sleep locks put thread to sleep instead
Could try to enable/disable interrupts on unlock/lock, but that gives too much power to program
Could also try a spin waiting for a single variable, but this is bad performance and unlucky interrupts can violate mutual exclusion (enters CS but hasn't set flag yet)
Could also cause deadlock with priority inversion (high prio thread gives up CPU cause waiting for I/O and low prio thread takes CPU, then high prio is ready and tries to get lock, but low prio has it, but then low prio never has a turn on the CPU again)

Spin Locks with Test-and-Set
Test-and-Set(int *old_ptr, int new):
- int old = *old_ptr;
- *old_ptr = new;
- return old;

init(*lock) {
- lock->flag = 0;
}
lock(*lock) {
- while (Test-and-Set(&lock->flag, 1) == 1);
}
unlock(*lock) {
- lock->flag = 0;
}

So this sets it to 1 before it enters the block, so only 1 thread can enter at any 1 point

Compare and swap(int *ptr, int expected, int new) {
- int original = *ptr;
- if (original == expected)
  - *ptr = new;
- return original;
}
Returns whatever values there so we know if it succeeded
void lock(*lock) {
- while (CompareAndSwap(lock->flag, 0, 1) == 1);
}
This produces identical behaviour as spin lock but will be useful in lock-free synchronization

Load Linked and Store conditional
LL acts like a typical load instruction, fetchs a value from memory and places it in a register
SC only succeeds if no intervening store to the address has taken place, when it does succeed it returns 1 and updates ptr, otherwise 0 and no update
void lock(*lock) {
- while (1) {
  - while (LoadLinked(&lock->flag) == 1);
  - if (StoreConditional(&lock->flag, 1) == 1)
    - return;
- }
}
void unlock(*lock) {
- lock->flag = 0;
}
Still spins until flag is 0, then tries to acquire using SC, if it succeeds it goes on, otherwise go back to spinning

Fetch-and-Add(int *ptr) {
- int old = *ptr;
- *ptr = old + 1;
- return old;
}
This is used to make a ticket lock which gives waiting processes a ticket number, and then increments the ticket once its done with a process. This ensures everyone eventually gets to go.

How to stop with the spinning? Just yield idiot (no one does)
void lock() {
- while (TestAndSet(&flag, 1) == 1)
  - yield();
}
Still, there is a lot of overhead for context switching and no prevention of starvation.

Let park() and unpark(threadID) be functions putting threads to sleep and waking them up.
We spin until we get an auxilary lock (guard lock), and if the main lock is free, acquire it. Otherwise add our threadID to lock queue and park(). To unlock, if nothing is in lock queue, just release. If there is something, get the first item and unpark it, then release guard lock.
In case we get interrupted just as we are about to park and another thread unparks us, we can use setpark() which just continues running in this specific issue (as opposed to sleeping forever)

Wait queues
wait_event(queue, condition)
wake_up(wait_queue_head_t *queue)

2 phase Locks: combine both ideas, spin a little hoping for the lock and then go to sleep

Condition Variables
Used for waiting a condition to be true

Semaphores
Simple but not always the right abstractions, good for some race conditions

Monitors, high level in java

Condition Vars encapsulates pattern of release mutex, sleep, re-acquire mutex
Always used in conjunction with locks
Operations are
cv_wait: releases lock, waits and reacquire lock before return
cv_signal: wake 1 enqueued thread (OS scheduling picks a thread to wake up)
cv_broadcast: wakes all enqueued threads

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
POSIX calls it sem_wait() and sem_post(), is of type sem_t and init with sem_init(&s, 0, max_val)

Binary semaphore (w/ value 1) can be used as a lock
A lock can only be used by owner thread, semaphore can be used by all

Counting semaphore: for resources with lots of units available
Producer/Consumer: pipes, bounded buffers, threads put stuff into and out of buffer
3 semaphores: mutex (for critical section) = 1, empty = 0 (which counts the number of items in buffer), and full = N (which counts the number of free spaces in buffer)
Only allows conditions check of x == 0

Deadlock
Specifically resource based ones, due to our limited resources
Processes wait until its available
Resources could be held by other waiting processes

Could get into issues with hardware (disks, processors, printers), but mostly virtualized in these days
More commonly, Synch objects (locks, semaphores, monitors)

Conditions:
1. Mutual exclusion
2. Hold and Wait (holding 1 resource, waiting for another)
3. No preemption (No stealing resources)
4. Circular Wait (closed chain of processes, such that each process holds >1 resource needed by the next one)
(4 implies 2)

Dining Philosophers
Make one philospher pick up the right chopstick first

Break mutual exclusion
Use architectural structure to remove locks, difficult for more complex situations
Break hold and wait
Need to wait for all resources to be available and acquire all locks at the start, also might not know all resource uses in beginning
trylock leads to livelock, since we could have 2 processes grab at the same time, and then give up. And then repeat
Break no preemption
too complex
Break circular wait
best way, total ordering of locks
Total ordering is to number all the locks, and then lock in increasing order, but this doesn't work in more complex systems.



We could try to use graph algos to identify deadlock, expensive and how to recover?
Usual way is to selectively kill processes

Most OS use Ostrich Algo: ignore and hope it doesnt happen again






























