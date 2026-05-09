---
course: "ECE568"
title: "ECE568 - Notes"
tags: [undergrad, notes]
---

All code and I/O turns into machine code, basically 6 figures for writing big numbers

Avoid thinking of memory as how we define variables
int x = 145258561;
0x41424344
Endianness also matters, intel is little endian: ABCD appears as DCBA in memory
Same binary 32 bits can have lots of different meanings, i.e. pixel color, pointers, ip address, etc.

Most security exploits depend on data being interpreted in a different way than intended

Stack grows down and holds local variables, and used in recursion
Data/heap grows up and holds globals

Confidentiality
Protection of data and resources from exposure
2 aspects of information or resources that are often important to conceal
- Content of data or resource (passwords)
- Existence of data or resource (metadata that knowing the existence of would be damaging)

Integrity
Trustworthyness of data or resource
- Was it altered?
- Can we authenticate who it really came from?

Availability
Access or use to data or resource as desired
- Resource is available if it is responding to requests
- Data are available if the service that stores the information is up
Availability is hard to ensure

Corruptions to:
- Confidentiality: Leak
- Integrity: Corruption
- Availability: Not available

Risk = P(threat) * P(vulnerablility) * Cost(compromise)

Human Factors: User Awareness and Assurance
Humans are the main cause of breaches
Not everyone understands security, who is using and who created it

Trust
Trust in specific components makes it more likely that a component will be a serious threat, and the more likely that an attacker can exploit it
Danger is that rather than actively assigning trust, trust is usually assumed

PAPER
Interesting: Reflections on Trusting Trust

Input Vulnerabilities
strcpy is the culprit
Thinking of systems abstractly will lead to such vulnerabilities
Exploits rely on specific idiosyncrasies of systems
Exploits break impossible or hard problems through creativity
Need to think outside the box to understand everything that is trusted and how we can violate it

PAPER
Buffer Overflows: Attacks and Defenses for the Vulnerability of the Decade

Address space layout randomization, non executable pages, etc. to protect against this in large servers, but not iot and small devices

Subroutines work by:
1. Push Input Params (our inputs to the subroutine)
2. Push Return Address (where to return to after we're done)
3. Push Frame Pointer (state information)
4. Allocate room for local vars
5. Push Registers

If inside main we call foo, we need to remember the next return address to go back to where we were in main after finishing foo. This sits close to the local variables, so if we can change local variables and overflow it, we can overwrite the return address


NOP slides, fill start of buffer with NOPs so that execution slides all the way down to Shelcode, in order to aliveate issues with uncertainty

If buffer is not large enough to hold shellcode (i.e. would overwrite return address)
Can split up shellcode or in another buffer somewhere
Sometimes can also append it after

Format String and Double-Free Attacks

Format String Attacks
Simple format string vulnerabilities
sprintf(buf, "%s", attacker_string)

Prints to buffer rather than printing to screen
Same thing as strcpy/strncpy

Safe version: snprintf(buf, len, attacker_string)
No buffer overflow risk, since len limits num chars written into buf
BUT attacker gets to specify format string

printf(buf);
printf("%s", buf);
First is command and data, and second one is safer, since only data is provided and command

What if there is a bunch more params than args?
snprintf(buf, 256, "AB, %08x, %08x, %08x\n", 2)
Printf just goes up the stack past 2 and start printing out contents of the stack (return pointers and the like)

Instead of just leaking, can we inject an exploit?
In most C "print" funcs "%n" assumes the current arg as pointer
printf("%n", pointer);
Says the next param is an integer pointer, and write into that location the number of bytes printed so far (currently 0)

%n basically modifies the memory pointed to by an argument
We can control a program with this

At the front of format string, place address where return adress might be stored
Put shellcode next
Put % args so that arg pointers point to the front of our string
put a %n at the end and overwrite the return address to point at the shell code in the buffer

Like, %n points to return address and we overwrite it with the start of our shellcode?
But %n replaces it with number of bytes printed so far (this could be immense, so we need to print a shitton)

To return this large number, we can use "%243d" which takes in 4 bytes input then writes integer with width 243, and %n will be incremented by 243

But this isnt good enough, would require several gigabytes of memory for 32 bit and is infeasible for 64 bit machines

Say were in 32 bit machine. Return addr is 32 bits, split it into 4 bytes
only need to write 4 much smaller problems (each at most 256 bytes of printing)
%n is a 32 bit return, %hn is 16 bit, %hhn is 8 bit
Uses byte pointers rather than integer pointers
Has dummy values inbetween (anything but 0)

%hhn takes the lowest 8 bytes of %n (so %n mod 256) and write it to addr
dummy values in between help to set this with %nnx i.e. (%12x), consumes the dummy values and prints out enough to change %n to write the right byte of the addr

Format string executes everything, even if its the safe version where the number of chars are limited, i.e. no buffer overflow but still execution



Double Free Vulnerability
Freeing a mem location that is controled by us is exploitable

p = malloc(128);
q = malloc(128);
free(p);
free(q);
p = malloc(256);
strcpy(p, attack_str);
free(q);

Not a typo, frees q twice

malloc is a doubly linked list of free and allocated mem regions
Info about a region is maintained in a chunk tag right before the region
when region is used, malloc marks the remaining free space with a new tag

Once mem is freed, it sets the allocated region to free, then it tries to combine adjacent free regions. If so, it removes the tags and then the entire region is free

There is an oppurtunity to add a fake tag, and if free is called on this fake tag, the memory controller can be overtaken and values could be changed.

In the above case, q points into the middle of it and is freed later (a bug), we can write a fake tag at the q pointer and then free q runs it

Fake tag has a prev pointer that points to the shellcode also in this malloc area
Next pointer points to the return address (not a tag but memory manager trusts you)

Once free(q) is called, fake tag is loaded, then the line:
tag->next->prev = tag->prev
is called. This changes the return addr to the NOP slide of our shellcode


Other Common Vulnerabilities
Attacks without Code Injection
libc. Using code already present. system() command executes commands like a shell

Instead of returning to shellcode, return to start of system() function
Injects a stack frame on the stack

Replace the return function and set the stack up so that system() args are there. No new code is injected but we have a very similar scenario

Attacks w/o overwriting return addr?
Function pointer rewriting: variable that can be dereferenced to call a function (if we overwrite it we can change the function executed)

Dynamic linking: program code needs to call funcs such as printf in dynamic libraries (goes out on disk and pulls libraries on disk in). Faster to run and updates are easier
Both caller of a lib func and the function itself are compiled to be position independent
To get absolute location we need, the dynamic linker uses the Procedure Linkage Table (PLT) and Global Offset Table (GOT)

If we can corrupt the table we win
In PLT, there is a mapping from library funtions to addrs (sprintf@1234)
If we change the pointer to point to some other code, we can change to system command
Binary disassembly gives the locations of these tables, and they always stay at the same addr

Return Oriented Programming
By selecting already existing sequences of instructions, located at the end of existing functions (i.e. right before the return), which we call gadgets, we can build up lego bricks for some shell code
Can start combining them and chaining them together.
Overflow the stack, change a return addr to point to first gadget, then the next one, and so on. So basically, we run each, return back to our corrupted stack area, and then go to the next gadget, and return again.

Deserialization Vulnerabilities
Reconstructs an object from binary into memory. Trusts it implicitly
If we can change the disk data, we can inject fake data structures into the code

Integer Overflows
Signed and Unsigned ints are confused
memcpy(buf, strm, len)
len is assumed to be unsigned. If its -1 then it blows up the buffer

Argument Overwrite
Instead of overwriting return addrs, we can modify other local variables in a program, in particular arguments to be run by sensitive functions like exec or system

IoT
Fault Injection Attack
if we fuck with the power and clock inputs of the IoT device, and decrease time of the clock
Usually each clock cycle has a fetch, decode, execute

Timeline
Starts the fetch, quickly increments PC
Then it waits for the next instruction to load
If we reduce the load time by force a lil bit, it has a chance to get the right one. If we do it a moderate amount it has oppurtunity to get some of it (so instructions are corrupted now and its random), if we reduce it a lot, no instruction loads, i.e. the previous instruction runs again

Useful for skipping instructions. I.e. check and see if a password is valid, just skip the jump instruction (i.e. removes the if)

Clock cycle hard to control, but power more likely. Inject small drops in power when trying to decode the instruction, we also get a corrupted instruction.
More dangerous, since its a random instruction now

To avoid this, we need hardware support. Ring buffer (independent local clock) that notices drops in clock cycles


Reverse Engineering
Legal complications for the white hat hackers
Loophole for interoperability (make it work with other things)

Defense
1. Make it difficult to control a location i.e. RA
2. Hard to overwrite that address
3. Hard to inject shell code

Stackshield, seperates control stack and data buffer. Fairly effective
Stack canaries, not on by default. Random canary value is placed right before the return address. Code checks if its changed before it returns, if it is, halt. Harder to bufferoverflow
Doesn't block format strings

Runtime checking: Libsafe
overrides unsafe functions, i.e. strcpy

Address Space Layout Randomization ASLR
Maps stack of each process at a randomly selected location
Application crashes rather than running shellcode

NX Pages (Non-Executable)
i.e. shellcode is on a NX page
Noninjection code is still fine. Return to libc, arg overwrite

Static Analysis, analyze code for common erros or issues. LGTM/Flawfinder

IoT Security
How do cloud service and IoT device identify each other?
Same with application firmware, is the information on the device safe?

Whats in flash memory?
Bootloader to turn stuff on
Data to be able to connect to services
App data

Generates private key using onboard RNG, 128-bit AES. Writes them onto eFuses on the processor, 1 time thing. Permenant 1 time write, read-only memory
Uses secure hash of bootloader and bootloader key to make a digest, i.e. a fingerprint of the bootloader code. i.e. md5 hash
Same thing on Data partition in order to protect and encrypt the data section
Then it restarts and checks if the digest signature is correct

Bootloader has a public signing key
Usable to check public sign the applications that ensure code hasnt been stored

Door Alarm
Cheap products usually use 433MHz frequency to transmit since that one doesn't need licenses
For more complex systems, sometimes uses rolling keys, i.e. every time i unlock a car the code transmitted changes

How to get over rolling keys?
Make device that sits in the middle, 2 antennas, 1 jams car reciever by transmitting at just below the frequency of the key. Other is listening on very narrow frequency for the right signal

Victim comes, clicks lock button once, signal is recieved, victim is confused
Victim clicks lock again, another signal recorded. Jamming stopped, signal 1 played, car is locked, Victim happy
In signal 2, change 1 of the bits in order to change the lock signal to unlock signal

Shodan is site for searching for what computers are running

Cryptography
Confidentiality: Secrecy of data, provided by ciphers
Integrity: Trustworthiness, provided by hashes
Authentication: proves identities, provided by signatures and Message authentication codes
Non-repudiation: prevents a principal from denying they performed an action, provided with the help of a trusted third party

Ciphers
Obfuscates info so that it seems random to anyone who does not possess a key, which can reverse the obfuscation
Based on trapdoor one-way function: easy to compute, but difficult to reverse, unless given the key

Kerckhoff's Principle
Security is based on key, not knowledge of the algorithm

Mifare Hack
RFID smartcards used widely, the algorithm was reverse engineered and things were hacked.

2 Good algos:
Factoring: z = xy, given z find x, and y. Easy given x
Discrete log: z = (x^y mod m), given z,x,m find y = log_x z mod m

Brute Force: try all possible keys
Cryptanalysis: relies on nature of algo, some knowledge of the plaintext characters

Ciphertext-Only: Adversary only has the encrypted messages
Known-Plaintext: Adversary has some plaintext and ciphertext pairs, the more pairs it takes, the stronger the cipher is
Chosen Plaintext/Ciphertext: Can choose plaintext and recieve ciphertext

Substitution ciphers are easy to break using frequency analysis, i.e. english monographs and digraphs have a known and varying frequency, i.e. "e" is the most frequency character

1:54
OTP (One time pad)
Key must be length of message, perfectly encrypted, but also perfectly unusable

Issue of Mallebility
If you know the plain text, the key doesn't rearrange the plaintext, so i.e. if the input were all 0's, and we xor w/ key, we get key as output, ruining everything
Also, 1 flipped bit in ciphertext means 1 flipped bit in plaintext, requires integrity check

Also needs good RNG

Strength of OTP
Ciphertext-only: Theoretically secure, impossible to break if used correctly (ie. only used once)
Known-plaintext: Easy break. XOR CT w/ PT to get key
Chosen-CT/PT: same as Known PT

In Practice, want key to be shorter than message
Efficient encrypt and decrypt
Computationally difficult to decrypt w/o key
2 types of ciphers: Symmetric and Public/Private (Assymmetric) keys

Symmetric Stream Ciphers
Similar to OTP, but uses key to generate pseudorandom sequence
Then key XOR plaintext, only need to do it 1 bit at a time, so good for video/voice
Issues with synchronization, entire stream could be corrupted due to missing bits

Symmetric Block Ciphers
AES, encrypt blocks of plaintext, 64 bytes at a time.

Stream vs Block
Stream is simple and very fast
Block is more common due to historical reasons


Shannon's Paper
Confusion: obscuring relationship between PT and CT. Make statistical analysis difficult, even with large PT/CT pairs.
Nonlinear encoding, i.e. breaking bits of messages up does not add up to the same message
Each character should depend on entire key

OTP have this confusion but are missing:
Diffusion: spreading the influence of individual PT chars over much of the CT
Each output bit is influenced by many bits

Block Cipher Design
Substitution cipher: one to one mapping (confusion), permutation cipher: transposes the plaintext (diffusion)
Iterated block cipher does this repeatedly

Like a neural network of XORs, splits, substitutions on the splits, permute all results together, and repeat


## Lecture 4

Substitution-Permutation Network
So much uncertainty introduced by key such that it becomes difficult to reverse

Then, even changing 1 character of PT results in a propogation of different bits to potentially all CT

Block Ciphers
DES: Data Encryption Standard
AES: Advanced Encryption Standard (more complex with matrix multiplication)

DES 56 bit key, block length of 64 bits (no longer secure with todays compute)
Uses a Feistel Network
16 rounds
Input split through left L and right R
L and R are swapped, then computation modifies one half using a pseudorandom generator based off of the other half and a portion of the key
Repeat 16 times

56 bit key is put through a key schedule to create 16 subkeys, one for each round

The pseudorandom generator is based on a P-S-P network
3 DES: use 168 bit key split into 3 then run Encrypu, Decrypt, then Encrypt

Electronic Codebook (ECB)
Message broken into block-sized chunks (last block padded), then each chunk encrypted independently
Bad since structure outisde of blocksizes still leaks through

Error Propagation
any errors will only affect corresponding block, and PT block will be changed randomly
Only need to retransmit affected blocks

Cipher Block Chaining (CBC)
Input for each block is XOR'd by the output of the last block, has an initial value which is only used for 1 message (doesn't need to be secret)

Makes 2 identical patterns look the same
Also modification of a CT block only affects 2 blocks during decryption (many bits for 1 block due to SP network, and single bit in XOR of second one)
CBC is a sequential only encryption but decryption can be parallelized

CFB (Cipher Feedback) and Output Feedback reorders blocks around
More efficient since no padding needed
OFB has keystream independent of plaintext

Stream Ciphers
For sending streaming data duh, audio/video
Operate a byte or bit at a time
Produced CT as long as PT
Very malleable
Closely related to OTPs, with a pad called a keystream (pseudorandom) generated based on a much smaller key

Synchronous Stream Ciphers, and Self Synchronizing stream ciphers

Synchronous means keystream independent of PT
s
Maintains a state variable, which is part of the pseudorandom generation
Basically a loop that keeps updating the state, and then the g(state) produces the keystream

Encryption is XORing the PT
Decryption is XORing the PT with same keystream
Initial state is just IV, like in block ciphers


Self Synchronous
Cannot be precomputed
Keystream depends on PT
State is a shift register
Each CT bit created is shifted into the shift reg and is fed back into our generator g
To skip forward in video, we load in the previous bits to fill the shift register, and then run it on the skipped value

Dangerous to use same keystream for 2 messages
Insert random data at the start to fuck with it

Still malleable, CT can be changed to generate related PT
Errors in transmission get passed onto the next n bits, where n is the size of shift reg

RC4 (Ron's Code)
Most common stream cipher

Key Exchange
The symmetric ciphers we've seen require 2 parties to have the same secret key
For any 2 parties to communicate, requires N(N-1)/2 keys total for a population of N

Trusted Server
Central key server delegates keys to everyone
Every user has a unique secret key
Trusted server T knows every one of these

A wants to communicate with B, sends request to T
T generates random K_AB and encrypts it once with K_A and once with K_B, then sends both to A
A decrypts own with K_A, then sends other portion to B, who decrypts with K_B
Now both share K_AB
No attacker at any position cannot decrypt it (unless of course A, B or T are comprimised)

Only needs N keys for a population of N

Issue where B doesn't know the identity of A, only gets {K_AB}_K_B
Can also replay CT messages so B doesn't know if A sending now or replay

Needham-Schroeder
Alice, T, Bob
1. A->T: {A, B, N_A}
This N_A value helps to determine whether its a replay or not, called a Nonce, like a pseudorandom number, changes every time
2. T->A: {N_A, K_AB, B (confirms with A that they want to talk to B), {K_AB, A}_K_B}_K_A
3. A->B: {K_AB, A}_K_B (identifies A)
4. B->A: A challenge {N_B}_K_AB
5. A->B: {(N_B - 1)}_K_AB
Makes sure that A is not a replay, since A and T are the only ones outside of B who can decipher N_B and -1 to it.

Kerberos is still in use, good design

T is an issue since it could be comprimised or attacked DDOS style
Single point of failure

Diffie-Hellman and Public Key Cryptography (RSA)
Secure comms w/o trusted server


## Lecture 5

DH uses short keys over insecure channels, not efficient for long messages
Based on assumption that discrete logs are hard to compute

All numbers (except 0) have multiplicative inverse as long as n is prime

Alice selects n, a large prime modulus, as well as a generator g of the field n, that lies [1, ..., n]
g is a generator of field n if for each y in [1, ..., n-1], exists x s.t. g^x mod n = y

g^0, g^1, ..., g^{n-1} yields all numbers from 1, ..., n - 1

A also picks random int x, computes
P = g^x mod n
A sends P, g and n to B, x is hidden
B selects random int y, computes
Q = g^y mod n
Q sent back, y is secret
A computes Q^x mod n = g^xy mod n
B computes P^x mod n = g^xy mod n

MITM attack
No identification
If E sits in the middle, then intercept both and fake communication between them

Public Key Cryptosystems
Uses a pair of keys
Asymmetric cryptosystem
Each user has Public/Private key pair
No patterns between Public and Private keys
Users distribute public, and keep private secret
Messages encrypted by 1 can only be decrypted by other

Shared secret is easy now
A picks x randomly, encrypts w/ B's pub, only B can read
Still no idea of identity

RSA is mathematically based on factoring and expensive
DSA is the distrete log one

For auth, message is signed w/ sender's private key, anyone can decrypt this using sender's public key, but only the sender encrypted this

RSA
Need value n, as modulo
RSA key generation starts with 2 very large primes p, q, and defines n = pq

4096-bit RSA uses 4096 bits to represent n
We can publicly share n, since no known algo to factor it into p, q

Public Key
Eulers Theorem, define phi = (p-1)(q-1), pick e coprime to phi, e is our public key (p, q, phi are our private key)

Use e to encrypt message to us
C = M^e mod n
M is PT, C is CT
Requires M < N, or else information loss

Want private key d to be multiplicative inverse of public key e, want
ed = 1 mod phi
d can be computed using Extended Euclidean method

M = C^d mod n
= (M^e mod n)^d mod n
= M^ed mod n
since ed = 1 mod phi, exists k s.t.
= M^{k phi + 1} mod n
= (M^{k phi} mod n) (M mod n)
Euler's theorem says a^phi = 1 mod n
= M mod n
= M
assuming M < n

RSA has poor resistance to spoofing due to multiplicative and exponentiation
encrypt(100,000) = encrypt(100) * encrypt(1,000)

Public Key Infrastructure (PKI)
A system where a trusted third party vouches for someones identity
Basically just signs off on saying this public key belongs to this person

B then sends A his public key along with certificate that has Trent's signature

PGP uses web of trust
Every user has key pair and can sign certificates
if alice verifies public key belongs to Bob, sign certificate saying so with her private key

Need ability to revoke certificates
Revokation certificate also should be signed by T


Hashes MACs and Digital Auth
Encryption often doesn't provide integrity and auth
Even w/o key, attackers can insert random data, replace message with random, replay old messages, reorder blocks, flip stream bits


Hashes
Tool for providing integrity and auth
used in Modification Detection Codes (MDC) for integrity
Message Authentication Codes (MAC) for integrity and auth
Digital signatures give integrity, auth and non-repudiation
Hash functions just convert large input into smaller (usually fixed size) outputs
H(m) = h
H() is lossy compression func, h is hash value / message digest, input m is the data preimage

Desirata
Preimage resistance: Difficult to reverse from h to m
2nd Premage Resistance: given m hard to find m such that H(m) = H(m')
Collision Resistance: Hard to find any m, m' such that H(m) = H(m')

One that satisfies all these is called an ideal hash, whose security depends on its length n
Resistance scales expoentially with n

2nd Preimage expects 2^{n-1} guesses to break
Collision Resistance is 2^{n/2} guesses to break, since we dont care which hash it is like we do in 2nd preimage

Modification Detection Codes
Integrity, e.g. in downloads
AKA Message Integrity Code (MIC)
Hash the message and send hash seperately
Hash sent through secure channel and message insecure
If encrypted message, no need for secure channel

SHA1 and MD5
Iterated functions much like AES and DES
SHA1 hashes 512 bit blocks, outputs 160-bit state

Message Authentication Codes (MAC)
Integrity and Authentication
h = H(k, M), where k is the secret key and M is message, this way, output h depends on knowing k, so if reciever gets M, h, then can compute H(k, M) and compare it to h to check auth

Issue is chaining like CBC
Except in CBC we store all intermediate outputs but here we only have final output
Then, attacker can take this output and extend the message to include more

HMAC (Hashed MAC)
Inner Key: key XOR constant value
innerhash = H(innerkey, message)
Take different constant value, XOR with key again, this is outer key
HMAC = H(outerkey, innerhash)
Removes ability to extend message

HMAC = H[(K ^ opad) + H[(K ^ ipad) + M]]

Hash Based Data Structs
Good to verify integrity of a set rather than just a single object

Hash Tree (Merkle Tree)
Good for big data lots of files
For each data block, compute hash and put as leaf node of tree
Then, for upper nodes, compute hash of the concatenation of the 2 hashes, very fast
Only need to recompute log n hashes for modifying data. No need to reread the entire data

BLOCKCHAIN
Uses Merkle tree

Digital Signatures and Certificates
Certificate is a messaged signed by a trusted entity
Ex. This public key xxx belongs to Dave, where hash of the message is signed by someone

X.509 Certs
Common format for certs
Web server using SSL (HTTPS) will send its X.509 to client, who can then use it to verify with the server's public key

Several parts:
Issuer: info about the certificate authority
Subject: info about holder, most important is Common Name, which is like www.amazon.ca
Expiry, Version numbers, Public Key, CA signature


## Lecture 6

Comms Protocols
Decide who will be communicating and what is sent
Identify attacker goals and threat vectors
Key recovery: attacker gets key, most damaging
PT recovery: recover plaintext content of encrypted channel
Message forging: fake messages, 2 types:
- Selective: can choose content
- Existential: cannot choose content

Attack types
Passive: listening to messages, recording
Active: creating/moding messages, repeating messages, ddos
Adaptive: learns something with each modified message, machine learning

Spoofing, MITM attack, with only Block/Stream ciphers, no way for B to tell that its been modified

MDC prevents this, without the key, no way to make the write MDC
Can still do replay attacks
Can prevent replays with nonces, which are random values included in messages, so MDC now contains nonce as well, can just leave nonce as PT in the message

Pick sequential nonce values so reordering attacks dont work
117

Block ciphers have modes, can hide patterns in the dataStreams are malleable, if i change this bit, then it will only change the opposite bit
Block ciphers are less proprietary and easier to find/easier to use

SSL/MACs
Why MAC over digital signature?
Faster to compute MAC
MACs don't need preshared key, digital signatures do
Math in MAC are a lot faster than the public key digital signatures
Need a certificate for digital signature as a client

Basic Web Server Architecture
Internet, leads to a first firewall, before a load balancer that puts client to certain web servers that handle requests
These webservers goes to another firewall, then to server and database

Web Authentication
SSL provides confidentiality and integrity
It authenticates the server to the client (can also go the other way around)
But it doesn't authenticate the person on the client machine (could be a hacker with physical access)
Web servers usually user usernames and passwords for auth

Basic Web Authentication
Uses http://username:password@www.website.com/
So if not using https, anyone can see it, even with it, still issues with bookmarks or history
Requires username and password every time
HTTP is stateless, so no way to store anything in the request in the protocol
Browsers hold onto the info for a long time, giving many oppurtunities to steal

Cookie-Based Authentication
Upon success, server makes a large random looking number called http cookie, and gives it to the browser.
On repeated request, browser gives cookie back and its used as a auth token
Could also be used for tracking requests from sam person, and server can decide to change cookie whenever

Cookies are not in url, also do not reveal username or password
Also expire after some time, and will be deleted after
Only way to make cookies stateful

COokies should be hard to forge
Should not be used w/o ssl, otherwise easy to steal
Web server can specify a policy with the cookie (like only use ssl cookies)
Should never be persistent, otherwise too long of a window of vulnerability for an attacker

Cookies can be random, but server needs a list of cookies to track users
Could make it easy and put username into cookie, but then easy to forge
Good way is to use cryptography, especially since youre basically sending messages to yourself

Cookies are also privacy concerns
Web servers can track within a site, but third pary ones can track across sites, i.e. advertising services.

This is how google and facebook tracks you

Browser based attacks are common
Drive-by downloads, XSS, phishin, persistent popups, browser history theft
They use GET/POST requests to get and send info toa web server

HTTP GET example
There is the request, i.e. type of resource, where to, which host, etc.
Returns a header which gives browser info on the resource, and a body, which is the content

HTTP POST example
Sends data and gets header and content back

Same issue as stack, have both data and browser commands in the same place

Very common for sites to execute small JS programs
Javascript can access cookies and browsing history
JS can also access cookie jar, which is dangerous

But, difficult due to same origin policy, scripts from 1 site cannot access or set properties of a different site

XSS
user injects script code into web pages to be viewed by others
Allows stealing of cookies

Reflected XSS
Tricks user with phishing email or smth
Attack is sent to website which sends it back to user
Needs vulnerable site and user to click on a link
Website is not modified as a result

Persistent XSS
Changes the website and attacks automatically
Website is modified as a result

Reflected XSS
Lets say user passes string to website, then website displays that string
Can take advantage of it by sending something else i.e. a script
Can use this to send a cookie
Uses the same authority as the server (same origin policy)

JS can perform arbitrary actoins on HTML returned to user, i.e. manipulate links, alter content
Web server should have sanitized this, poor input validation

XSS is very similar in this way as buffer overflow input validation, but much easier to exploit, since no need to guess stack or get access to machine

Persistent XSS
Posting own content. Easy since WS wants to allow users to post rich content like pictures, widgets, nice fonts, etc. But also dont want to post XSS
Most websites perform input validation on user posts, otherwise, all new visitors gets distributed the XSS

Samy Worm
MySpace filters out common <script>, <a>, and onclick tags
Dont filter out scripts in CSS tags
Some browsers allow variations on script tages, i.e. java\nscript
This worm infects anyone who visited an infected page, by adding Samy as a friend
Got millions of friends within 24 hours

Very difficult to remove all script code, as there are many ways to obscure JS code
Could also convert all special characters before sending it to user
i.e. < turns into &lt;, so the WS knows its data rather than a command
Limiting since need to identify all I/O sources and make sure to do so for all of them

Another option is just whitelisting, only allow safe set of characters, rather than not blocking all dangerous options (blacklisting)
Limits the richness of input

HTTP_only cookies, which are unusable by JS
Limiting usability of cookies, since sometimes are legit uses of JS application

SQL Injection
Injects SQL code into database layer
Take input from HTTP request and uses it in a SQL query
Without sanitization can send arbitrary SQL commands
Get rid of all later code with --, i.e. comments it out

HTTP Response Splitting
Vulnerability that allows splitting the HTTP response header into spoofed header and body
Header and body separated by carriage return and line feed sequence
Say that the user inputs the language in the header
Attacker can send a request with language set to carriage return and line feed sequence, i.e. splits the header
and everything afterwards gets processed as body, i.e. we can include a script right after

Cross-site request forgery CSRF
allows unauthorized commands from user to WS
Attacker tricks user into visiting website with link to site user might be currently on or visited recently (i.e. bank site with valid cookie)

Has same origin been violated? no, its the user sending it and links to other websites are allowed

Defenses against CSRF
Limit auth cookie lifetimes, which inconviences users
Check HTTP referrer, visiting a website has the url of the previous website that the link followed, but ways to fake it
Require secret token in GET/POST params, more complexity
Other secret thing required in GET/POST params

Passwords
People pick easy ones, can be dictionary attacked
Tend to use the same password for everything
Auth is not mutual, users don't know if they're sending passwords to right systems (could be XSS)

Passwords should never be plaintext
One way hash, and then only store the hash
bcrypt is for password hashing

Unix stores password hashes in /etc/shadow, rather than /etc/passwd
Old linux distros used to only use the first 8 chars of password

Password Salts
Initialization for passwords, hides patterns
Let's say attacker breaks 1 password, i.e. finds p given H(p), will have found all users using the password p, since H(p) matches
Adding a salt (different for each user) to the password before hashing solves this
Don't need to hide salts

Static passwords can be broken with enough time
One time passwords are like mobile auth, reduces risk greatly
Can use the shared key hash n, then other person sends n + 1 hashed back to auth

Multi Factor Authentication
Something other than a password
can be something user has (usb key), something user is (biometrics), something user can do
MFA makes it harder for attackers to pass everything first
Smart cards have microcontrollers in them that can effectively generate RNG numbers and hash them for offline transactions (have their own keys)

Biometrics: Fingerprints, Iris, Retina (pretty secure)
Gait Recognition (non instrusive), Face recog, Speech recog

Moves from binary to probablistic model
FRR: False Rejection Rate
FAR: False Acceptance Rate (Birthday attack problem)
FRR is accidental rejection and FAR is accidental allow access

Turing Test: Server wants to check if user is human
Wanted to see if a written communication could dicipher between human and computer
CAPTCHA is a form of this
Nice since no human needed, easy to use
CAPTCHAs have been getting weaker as CV algos advance tho

Authentication
As number of sites grow, the complexity of passwords decreases, i.e. repeated usages
Each website needs its own auth, user registration, and password recovery
Also have passwords stored everywhere

Federated Identity
Bunch of webpages all agree to use central Identity Provider
Single service to maintain username password
Handles new user and password resets

Kerberos System
Client wants to print on network printer
3 systems
1. Authentication Server to validate authentication (can be user/pass, biometric, etc.). Gives a Ticket Granting Ticket (states that "this is courtney"). All this server knows is how to identify people (no idea what privelges you have)
2. Ticket Granting Server: authorization role. Doesn't care how authentication was done, validates the signature. We give it the ticket granting ticket and a request to use the printer. IF we are allowed to use the printer, it gives back a ticket, saying that we can access the printer.
3. Printer: takes in ticket, prints.

Very independent and seperated systems
Authentication, Authorization, Service

Single Sign on is the action, whereas Federated Identity is the how
Systems are usually both, i.e. google and uoft
Login via 1 service, then use that auth to access other services

Only SSO?
No outsourced identity is being provided to other providers, i.e. Amazon, ECF
SSO-only systems are rare, since SSO systems want to federate (user tracking across sites)
Federation-only, less usual, might be systems that don't trust each other, requires re-authentication each time you use a new service, but still uses central auth server

Typical Flow today:
1. User auth with identity service provider
2. Service sends user unforgable token proving their identity
3. User sends this token to service they want to access, and service accepts this in lieu of authorization
4. Service now has certified identity of user

OAuth
Used by Facebook Google, most common providers
Authorization, not Authentication
2nd stage of kerberos
Authentication: Is this the correct person
Authorization: What is this person allowed to do

i.e. OAuth asks if website can get access to your username on FB/Google

Common protocols
Authorization Code Grant
3 parties in any authorization/authentication
1. Resource Owner (user), dunno why named that
2. Authorization Server (Facebook)
3. Client (Zinio, the website)
Backwards smh

Steps
- Website sends you its own website id and a redirect
- Go to Auth Server, user auths and grants permission
- Auth Server gives you auth code
- We send it to website
- Website sends this auth code and redirect uri to auth server, along with a client secret (wants to get some information on the user)
- Auth server gives access token to site
- Website sends it back with a request (i.e. wants the name of user or their onedrive files)
- Auth sends back that data

User participates in this handoff in order to reduce chance of MITM attacks and other spoofing/phishing

Federated Id
No need to make your own authentication
User credentials all in 1 place

Security Policies
Govern how system handles information, used by regulated entities, Government, Military
Based on security models that are intuitive but rigorous
Can change who can view document files, i.e. public to secret, requires systems that can tag files
Mandatory Access Control policies, trump any discretionary access control policies

Maintaining Integrity/Secrecy of data are at odds with each other

Confidentiality Policies
identifies who is authorized to access
protect info leaks
Military applications, protection against espionage

Integrity Policies
Protect against corruption or loss of data
Used by companies

Bell-La Padula (BLP) Models / Multi-level Security Models (MLS)
builds confidentiality policies
2 elements
Subjects are users, and Objects that are data and resources
creates a mapping between subjects and objects
Classification levels: Top Secret, Secret, Classified and Unclassified
Categories: HR, IT, POTUS, etc. Groupings of Subjects

Each object comes tagged with a classification level and a set ofcategories
Each subject has a security clearance up to some level, and is a member of a group/category

Creates a structure that prevents leakage of information
Let's say someone at Secret level gathers information from Secret, and public levels, now, that processed data has to stay at Secret or higher, i.e. Secret people can write TS data, but cannot write Public data. So writes always go upwards

Biba Integrity Policy
Other direction, doesn't want to corrupt data
e.g. Lab results at top level, then academic paper, then Blog post
Can only write down, don't want to corrupt results

Maintaining secrecy needs write up, Maintaining identity requires write down

Side Channels/Covert Channels
So far, we looked at intentional inputs and outputs
System likely has number of unintentional I/O channels that are exploitable

Side channel allows unintentional information flow in/out of system
- User activity
- Sensor data
- etc
Channels can be R/F leakages, Power usage, Event timing

More exploitable when in hand/physical
Smart cards, IoT devices, Mobile devices, Cloud

Timing Analysis
Execution time leak important info
i.e. checking password uses strcmp, which has runtime proportional to number of matching chars

Solution: algos should have constant or randomized runtime, independent of input

Electrical Shielding
Monitors (even LCD) can leak EM rays which can be picked up, amplified and then reconstructed
Same idea with keyboards

Power Analysis
Power input to circuit is often an unintentional output that can leak considerable information about system operations
IoT devices, smart cards

Almost every electronic safe lock has circuitry and keys inside, but batteries outside (don't want to be locked out for good)
Eavesdrop on the power cord
Oscilliscope, uses voltage tracking



## Lecture 8

Power Analysis Obfuscation
One way is to make code less efficient, or add noise to the power usage in order to confuse the ML algos learning how to detect it
Another way is to alter clock speeds slightly (not enough for instruction skipping)

There are other channels as well, i.e. audio from keyboards, videos of people typing, even reflected screen images from glasses and other reflective surfaces

Covert Channels
Systems have a security model detailing how information should flow through a system when communicating explicitly
Covert channel is one an attacker has made intentionally, allowing implicit information flow.
e.g. 2 processes can communicate 1 bit of information by holding or not holding a shared lock
e.g. a process can vary its runtime by causing many page faults

Side channels are different in that they are not intentionally created

Covert channels can exist as long as actions of 1 process affect the actions of another process, even if there is no explicit communication between the 2

Non-Interference property is when any sequence of inputs to a process will produce the same outputs, regardless of inputs to another process
This is difficult especially in shared environments, where the memory/cache, cpu and disk are all shared between processes

But not every channel that violates this property can be used as a covert channel
senders must be able to control what is transmitted, and recievers must be able to interpret the info sent
Throughput is also important, 1 bit / hour is unlikely to be useful

Network Security
Internet Protocols
Address Resolution Protocol (ARP) discovering MAC addresses, first few bytes identify manufacturer and the others are the serial number

Internet Control Message Protocol (ICMP) is used within network to send messages from IP layer to source host, i.e. host not availible, timeout, etc.

TCP/IP is a protocol for routing packets between 2 connected endpoints

Border Gateway Protocol (BGP) used more by larger corporate entities

Domain Name System (DNS)

Layers:
Application - has the actual message to be sent
Transport (TCP, UDP) - breaks message into chunks, appends a TCP/UDP header to each so it knows where its going, where its coming from. No signing or cryptographic identity on this
Network (IP) - has an IP header and keeps going along
Link Layer - Reaches end, has either wifi headers or ethernet headers

IP Packet format
OS creates IP packets, sets source/dest on each, protects data from accidental corruption with a checksum, but easy to redo checksum by attacker
Heavy trust that no one is lying

Common Attacks
SMTP (Email)
Integrity: Anyone can forge or alter contents
Confidentiality: Anyone between sender and recipient can read it, coz its in PT
Availability: If email drops, no one knows that it did.

Unless wrapped in something like TLS, not very good security

IP Layer uses IP addresses for routing packets
ARP maps IP addresses to MAC addresses, so IP packets can be sent to the link Layer
Basically, translates from MAC to IP and back

ARP is simple and uses Broadcasting:
- host wants to send packet to IP addr A, it will do a ARP broadcast to all devices asking if they own that IP addr
- Everyone ignores except owner, who responds with their MAC addr
- host sends packet using the given MAC addr

Any attacker who has full access to a machine on a network (i.e. a host) can easily spoof ARP requests
Can make all traffic route through them by responding to all ARP requests
Called a MITM attack

Each host keeps a cache to remember where to send next packets to, i.e. LRU cache
The MITM attack just yells that it owns all the IP addresses now and the LRU cache entry is updated

Need to be on the same subnet/router, i.e. someone in bahen cant MITM someone in Robarts

ICMP "Smurf" Attack
Generates lots of network traffic
Floods a victim machine with ICMP packets from different machines
Attacker sends a ping stream (ICMP echo requests) to an IP broadcast address with a spoofed source IP address of victim machine
Basically if you ping broadcast address, every machine on the network responds with the desired packet size, then we send say that our IP addr is the victims, so the victim machine gets overwhelmned by these requests
Furthermore, can be repeated on a loop

TCP Handshake
Steps:
1. Client sends a SYN (sychronization) packet with its ISN (Client Initial Sequence Number) over to the Server. Wants to open a socket connection on port whatever is the message
2. Server sends ACK (acknowledgement) packet with the ISN_Client, along with a SYN containing its own ISN_Server, saves the client IP and ISN it sent to the client
3. Client sends ACK with ISN_Server
Hopefully these ISN's are random numbers

This is the 3 way handshake, and the ISN's just help the client and server tell if a packet was dropped, rearranged, etc.

This is the only protection that this TCP handshake provides, known as a weak authenticator, since it is just a number and not a cryptographically strong one.
But if the numbers are wrong, then the connection is not set up

Attackers can forge a packet with source IP addr set to a client's address.
This could be used to obfuscate the real sender, or get around a firewall, i.e. china firewall

Forging the source IP does not allow attacker to recieve packets, but if the server ISN can be guessed (in older systems its still sequential), then the attacker can connect to the server as the victim client

This is called TCP connection spoofing, but the attacker never recieves packets, it can only send. All packets get sent to the victim source IP and are dropped.

TCP Reset Attack
There is a TCP packet, RST, that if recieved, both parties will drop the TCP connection.
Attacker spoofs the sender connection and sends RST packet to reciever, requires IP spoofing and guessing currest Packet SN

TCP SYN Flooding
How DDOS attackers are done against large hosts
Attacker sends lots of conn requests from spoofed IPs
Victim allocates resources for each until some timeout, but OSs have a upper bound on these half-open connections
At some point, the queue is exhausted, then no more requests are accepted, leading to denial of service

Defenses: reduce timeout time, drop connections randomly, use SYN-ACK cookies
These cookies are kind of like HMACs of the incoming request
ISNs = H(src addr, src port, dest addr, dest part, rand), where the rand is a secret key (global) held by the server and never shared
So if the connection wants to return, it will use this ISN generated by H. This means that server has no need to save state
Honest Client just sends back the HMAC, and server recomputes H with its secret to check if match

Basically, server generates keys only it could make and sends them off and forgets it
Only talks back to client if client ACKs the same key back, which can be verified through the hashing

Couple of risks: If secret key is disclosed, then the attacker can fake that last ACK and spoof the last connection
Lets say we have a Firewall protecting some corporate machine. Let's say it blocks all incoming connections on port 22 ssh server (might be only used for internal purposes)
On the router, there is only a small CPU which cannot inspect all packets deeply
So what it does instead is it looks at the first SYN packet that comes, and determines which port that packet is trying to go to. (i.e. if its port 22 itll drop it)
So it doesn't look at the third ACK packet from client, which means that if the secret key is leaked, the attacker can forge a hashed SYNACK cookie and connect to port 22 without being blocked by firewall. This abuses the fact that SYNACK cookies means that the server has no memory of initial SYN packets, otherwise we run into SYN Flooding issues again

Border Gateway Protocol (BGP)
Internet is broken up into Autonomous Systems (AS), which are independently managed and connect to others via gateways (e.g. an ISP like Bell)
These gateway routers comm using BGP protocol to update routing info, i.e. if something need maintence BGP detects and updates routing with alternate routes to destinations. This is done in a peer to peer fashion, with asking neighbors

Lots of blind trust in routers

Attacks on BGP
Advertise "good" (not good) routes to destinations (MITM attack at a larger scale)
This is possible since no authentication of peers, BGP packets, or routes advertised by peers

DNS Domain Name System
A hierarchical naming system on the internet
www.ece.utoronto.ca <-> 128.100.131.138
root is top level and ca is a child of it

DNS maps names to IP addresses using authoritative name servers
Each domain has some name server that manages its mappings
This can in turn assign other authoritative name servers for sub-domains

This hierarchy makes DNS distributed, and is cached, so theres no need for a central register to continually update and be looked at (a single point of failure)

DNS Lookup
Client performs a DNS lookup/query to a local DNS software called a resolver
which queries the name server at the top level of the DNS hierarchy
Each NS gives info about the Auth server (name of server and possibly IP) one level down in the hierarchy
Resolver Repeats this until IP is returned
ca -> utoronto -> ece ....
Each query comes with a unique query id

DNS Cache Poisoning
Users have implicit trust in DNS mappings in name servers, but no way to auth them
If attacker and update DNS server's cache with bogus mappings, then hosts will be served these poisoned mappings
Possible due to some exploits in DNS software (BIND 4.9 had buffer overflow)
Or we could spoof a DNS response for single hosts, or entire domain

Spoofing
Let's say we want to poison the cache of the NS for UofT, such that when a victim comes along and asks for bankofsteve.com, they recieve a bad IP
We need 2 machines 1 outside of UofT network, and 1 inside, we'll call these OO and II

1. II asks NS for bankofsteve.com's IP
2. Resolver sends to root server with QID 1000, wheres BOS.com?
3. Root returns QID 1000, refers to NS.BOS.com
4. Resolver sends to NS.BOS.com with QID 1001, wheres BOS.com?
5. NS.BOS.com knows and returns QID 1001, BOS.com is at 10.1.1.1
6. NS repeates this back to II

But OO steps in right after step 1, and floods the Uoft NS with forged QID's coming back saying that BOS.com lives at 10.9.9.99
If 1 hits, the resolver is happy and sends back that IP to the II
Then, the resolver caches this poisoned entry for BOS.com and returns this addr to the next users

Requirements:
- Needs to be somewhat simple to guess QID
- The next user doesn't type in https:// or that BOS.com doesn't use https://

Bigger attack
Poison an entire domain

II sends queries to NS for www123456789.BOS.com where it changes the random numbers every time to ensure cache misses
Instead of spoofing just the last message where we lie and say that BOS.com is at 10.9.9.99
We instead spoof the previous message, that the Authritative NS for all things BOS.com related is at our machine
If the correct NS is cached, it is evicted, and our device now controls all BOS.com traffic thorugh this NS

We can spam DNS server requests with data packets within the hostname like wwwHIIMJASON.bankofsteve.com and even locked down servers will connect to NS's what we control and send them the DNS packet with data inside, then will return IP addresses which can also contain information through them
Bypasses restrictions on TCP connections. Firewalls generally don't look at DNS connections
Look at Iodine, Open Source project

DNS Rebinding Attack
DNS Poisoning replaces mappings for victim domain with attacker IP
DNS Rebinding changes mapping for attackers domain with victim IP, i.e. other way around
Bypasses the browser's same origin policy, since now both attaker IP and victim IP appear on same domain

Attacker, NS that attacker owns | Firewall | Victim / Database with information
Attacker first gets Victim to click on a click controlled by NS that attacker owns
NS sends that attacker.com is at 1.1.1.1, and a TTL (time to live) which says how long a computer should cache this result for
Victim connects to attacker.com and pulls up a webpage
On this page, theres a script which after a moment, tries to pull up something else from attacker.com. Since TTL is small, asks NS again for the attacker.com IP, says that its 2.2.2.2 with short TTL. Where 2.2.2.2 points to some local database with information we want, we fetch some data from it
Then, after a short time, a script says we need to POST some data to attacker.com, goes to NS again, then attacker.com is at 1.1.1.1
So we send our data off to our machine

The victim purely thinks that it pulled, pulled and pushed to the same attacker.com

Possible defenses
Browsers pin DNS/IP mappings for all first DNS responses
Block resolution of external names to local IP addresses at local NS

Distributed Denial of Service DDoS
Making a system unavailable. Consoom as much as possible
Either target bandwidth or memory usually

Bandwidth attacks require flooding the server with packets, i.e. attacker needs more bandwidth than the victim
One way to do this is to build up a botnet of comprimised hosts, and then simultaneously attack a single target. This is DDoS

The attacker sends out instructions to handlers, and the handlers send out instructions of where to attack, how, and when to each agent (the comprimised machines)

Cryptographic Protocols
Protects against spoofing and injected data, but not against DoS

Application layer: SSL, SSH
Transport layer: Cryptographically random ISNs for TCP/IP
Network layer: IPSec

SSL is connection by connection, i.e. every connection needs some code to set it up

IPSec
Used for VPN like services, developed by the IETF
Provides Confidentiality, Integrity, Authentication of source, and replay protection
2 protocols:
Authenticated headers (AH): which provides everything but confidentiality
Encapsulating Security Payload (ESP): provides everything

AH protects IP packet (except the dynamic ones that change in transit) using a MAC stored in AH header
ESP encrypts everything inthe contents similar to SSL

IPSec can be used even when all routers on Internet are not IPSec enabled. 2 modes:
Transport mode: both endpoints support IPSec, but intermediates do not. Encrypts/Auths packet payload, similar to SSL/SSH
Tunnel mode: Endpoints do not support, but gateways do
Encrypts/auths packet HEADER and Payload, encapsulates in a regular IP capsule

Can protect everything going between 2 computers

IPSec vs SSL
SSL doesn't require special client software (built into browsers)
SSL works better with firewalls unless IPSec and Firewall are on same device
IPSec has poor standardization



## Lecture 9

Physical Security
Security design: dont open door unless valid token presented

Goals
Alice cannot read the file / Alice cannot open the door
Charlie cannot forge a message from Bob / Charlie cannot copy a key from Bob

Hard to upgrade physical, need to retool production line
Hard to replace locks, very expensive

Bigger risks: Property, lives

Culture of Secrecy: lock smiths and manufacters protect their secrets, repeats of old exploits like in software

Keys and Password Keys get more and more complex as attackers get better picking tools or more powerful compute power

Keys start getting more and more bits put into them

MFA has also been around a lot, bank deposit box, needs to bring key and a signature that has to match

Design vs Implementation
Majority of vulnerabilities comes as implementation decisions, not design ones
For both physical and software systems

Result of infeasibility / tradeoffs of production
Minute manufactoring tolerances make it such that 1 pin stops the lock from turning 1 at a time
Allows us to tackle it 1 bit at a time

Input validation
Overlifting Comb attack, cheap locks have too much space and spring at the top, so we can just shove the entire thing to the top
Chubb's lock would be able to tell if an attacker overlifted a lever, like a stack canary. Completely locks the lock

Also used gunpowder to blow the lock apart
Bump keys
Physical keys can be duplicated like a replay attack, are unencrypted, are not changed often

Key codes often are stamped onto the side of a key
Higher numbers are deeper cuts

Key blanks basically hold everything useful
Some now need moving parts that are hard to replicate as 3D printing becomes easier
Other solution is to just make them illegal, but same issue as a secret encryption algorithm's strength relies on the algorithm being a secret

When early combination locks were put on ships, they would often unlock themselves due to the motion of the ships aligning the unbalanced wheels

Can also impression keys, show blank into hole and wiggle around, read the subtle marks of there the pins are stuck to file down more

Privilege Escalation
Master Key system, in software as well
Set uid program, sudo command, etc.
In real world, this is a master key system. Higher and higher levels can open more and more locks

How it works is just 2 cuts in each pin
Given a regular key and a couple of blanks, we can reverse engineer the master key (file everything down except 1 pin, then file that down until it unlocks the door, and keep going until it unlocks it again, gives us the 2 positions of cuts in that pin)

Safe Relockers
High end safes have a web of sensors that detect attacks
Impact, cutting, high temps, stack canaries
In physical systems it'll relock safe on detection

Smart Keys
Need physical unlocking and cryptographic handshake between key and lock to unlock
Can easily expire lost/stolen keys
Very difficult to audit the electronic portion (very proprietary protocols)

Atomic Operations
Highest security assurances comes from designs where the entire key is tested as 1 single atomic operation
Prevents attackers from breaking down the problem and attacking individual components


Malware
Viruses, Worms, Rootkits

Malware is malicious software
Hostile, instrusive, annoying
Could be destructive, or could stay hidden and track users, or steal compute resources

Viruses and Worms are replicating
Rootkits alter the operating system, actively camoflouges itself from detection
Trojans appear good, but perform malicious actions
Backdoor allows bypassing normal auth procedures
Spyware intecepts interactions with the device

Viruses vs Worms
Both replicate automatically
Both consume resources and can be distructive

Viruses spread secretly, and latch onto a host program (not standalone), usually slow and steady spreading. Sometimes requires human intervention to be spread
Worms want to spread as fast as possible, stand alone program, spreads without human intervention

Viruses have 2 goals:
- hide itself
- replicate itself
Inserts themselves into existing programs
Runs whenver they do
On run, it might replicate itself into other programs

Code signing makes this a bit harder, so it sometimes propagates to data files, anything from like .doc .pdf .jpg

Early viruses infect boot sector

Virus insertion
If it overwrites the start of a program, it copies the overwritten part to the end, runs the virus first, jumps to the end,  then back to program to keep the usual execution
Otherwise, insert 1 jump instruction at the start to jump to the end where the virus is, run it, then jump to program

Virus scanners look for signatures, bits of code corresponding to instructions found in known viruses
Companies use honeypots to gather new malware, which are manually analyzed to make signatures, sometimes can be automated
These signatures are updated periodically

Signatures should be long enough that legit code can be identified as infected, false alarms
Usually happens with windows updates, the antivirus quarantines the new system code and it crashes the PC
But if its TOOO long variants of viruses are not detected

EICAR Anti-Virus Test
A way for anyone to test their anti-virus software
Not a good idea to test with real viruses on real world systems
EICAR standardized a common test signature for all anti virus to detect
Put the string in a windows file, try running it and a antivirus program should detect it

Polymorphic Viruses
Modern viruses use polymorphism to evade detection by varying the virus payload using encryption
usually simple XOR, so signature scan is defeated
Each replication of virus, random key changes
Only thing that is common is the decryption engine, which could just be a couple of lines

Not making the encryption hard to crack, moresor just to fuck with the signature scan

Detecting Polymorphic Viruses
Run files that are suspected to be infected
Simulate the execution and wait for decryption instruction, so that it can detect if the file is infected, if not it wont do the decryption
But then attackers just delay or try to detect this sniffer

Metamorphic Viruses
Most advanced uses metamorphism
Changes code on each infection by rewriting themselves
No need to decryption/encryption

Code changes:
- Change register allocations
- Equivalent instruction sequences
- Change orders of code
- Integrate themselves into different parts of program\

Detection is difficult, viruses leave markers on infected files, otherwise, it might keep infecting it and eventually running these files will run the virus n times and have it be super slow
Its like how viruses dont want to kill their hosts quickly



## Lecture 10

Worms
Want to spread as fast as possible before the vulnerability is patched
After a victim machine is located worms load itself into the system, then searches for other machines
So the growth rate becomes exponential, no reliance on human interaction

Morris Worm was one of the earliest worms
Main server program: did the worm's main work like infecting the machine and searching for other hosts
Also had a bootstrap/vector program, which was the bit of code passed through the vulnerability and was what brought in the main server

Morris worm exploited some early vulnerabilities in order to run its vector program
Buffer overflow, DEBUG options giving root shells, reading unencrypted passwords, connecting to trusted machines the victim machine had access to w/o a password

Worm also hide itself
Tried to not infect already infected hosts
Deleted files after they were loaded into memory, so it was hard to detect through listing files
Common amongst current viruses and worms

Modern worms improve spreading speed:
Hit lists: List of ideal hosts that have desireable properties, such as high bandwidth, big corporations and organizations
Local vs Random IP ranges: local hosts are faster to connect to
Use UDP instead of TCP, since UDP has no handshake, so not a latency limit, only a bandwidth limit

Stuxnet did physical damage to nuclear power plants in iran

Zero-Day exploits
Previously unknown, exploitable vulnerability
About a dozen a year
Black market can buy for around 50k to 1m dollars

Stuxnet used 4 zero day vulnerabilites
Another thing is that it had features to bypass the security check in Windows, the one that says no verification of who published this software
Windows uses a signing mechanism to validate drivers and os files
Stuxnet had virus files signed using certificates (i.e. had the private keys) from JMicron and RealTek (consiracy both HQ's adjacent in a business park in Taiwan)

Stuxnet was controlled and monitored by 2 websites
One pushed new payloads, and another collected reports
Pointed to Iranian nuclear production due to the hosts that were infected
Initial infection points were all related to Iranian nuclear production

PLCs (Programmable Logic Controllers)
small programmable controllers, to automate mechanical systems
Poor security, usually protected by assuming theyre isolated on a internal network
Usually controlled by some PC on the internal network

Stuxnet got access to the PLCs controlling the centrifuges enriching the uranium
Got access to 1000s of industrial control systems around the world, but did nothing to them
Looked for specific controllers made in Finland and Iran
Only ran payload if facility had exactly what the iranian facility had
Stuxnet send commands to rapidly speedup and slow down centrifuges, disabled alarms that would go off if this occured, and intercepted and changed status reports from centrifuges

Would lie dormant, fuck shit up, then lie dormant again

Prevent attacks by patching systems, disabling unnecessary services, and firewalling internal services from becoming external

After worm is infected, kill the vulnerable service, and create a signature for worms at the network layer, so it never reaches the machine
Polymorphism / Metamorphism could start to be used to circumvent this

Commercial tool called nesus
Open source is greenbone

Botnets are collections of comprimsed machines running malicious code under a command and control structure
Software installed with worms, trojans or backdoors
Used for DDos, spamming, key loggin, spyware, etc.

Remote controlled for coordinating bot machines, uses IRC, HTTP, covert channels, optional encryption

Control server changes depending on hashed time of day, a way to obfuscate the botnet


Rootkits
Software designed to hide the fact that a system has been comprimised
Subverts mechanisms from reporting on processes, files, registry entries, etc.
Rootkits can be persistent or memory based (memory doesn't survive reboot)

Most rootkits are in kernel mode (system level)
Intercepts system calls, changes kernel code or data structure, modifies returned results

Even lower level is Bootkits, which take over system BIOS

Rootkit Defenses
Host/Network based signature detection
File integrity checks that bypass system call (direct disk access)


Content Type Attacks
Other vectors of attack through data files
Any rich file format like JPEG header files, PDFs can bring in viruses

JPEGs are reasonably simple, but multiple vulnerabilities have come up in the parsing of JPEGs

Compression Bombs
A single very large black image is compressed down to a reasonably small size by zip, or jpg, or png
So when it is uncompressed to be shown, could take up 100s of MBs of memory
Size limits don't solve this

Since the format specs for PDF and DOC files are so complex now, very often vulnerable code

Content type attacks work similar to viruses
Loader at the start goes and runs exploit, then exploit finishes and goes displays the file

PDFs are the most targeted format most recently
Lots of attacks open sourced
PDF spec is very complicated so the parsing systems often can hold zero day vulnerabilities

Data is uncompressed by default, but can be compressed to obfuscate contents, making PDF files hard to check for malicious code
PDFs can contain JavaScript, run automatically on document open
For actual reasons, useful for PDF forms

PDF spec has a lot of encoding options in its spec, making it difficult to even recognize a single line of code
Exploits can also be triggered by annotations, forms, etc.

PDF files also have other attacks in the parsers
CVE-2008-2992 had a specific printf implementation which was exploitable to run shellcode

Turning off library features is breaking standards
Antivirus is reactive
Adobe Reader has DEP (non executable stack/heap) by default
But we've seen ways around this (return oriented programming)

Future Trends
Dorifel UTF8
Virus to infect systems with another virus that stole banking credentials
Right to left unicode vulnerability to hide itself

UTF8 replacing ASCII
Unicode character U+202E is the Right to Left Override (RLO)
Which switches direction text is displayed
Resume_John_Al[RLO]cod.exe
Resume_John_Alexe.doc



## Lecture 11

Cloud Computing
SaaS (Software as a Service): Infrastructure like hardware, the languages/DB and the software application all included
PaaS (Platform as a Service): You provide Software, it provides infrastructure and language/DB
IaaS (Infrastructure as a Service): You make languages and DB and software

SaaS: Salesforce
PaaS: AWS
IaaS: Amazon EC2, GCP

PaaS and SaaS bring in general software issues as we saw before
We will focus on IaaS

First, it starts at hardware, we're paying for the compute, Air conditioning, protection, backups, etc.
We rent the virtual machines running on top of it
Hypervisor is the OS sitting on top of the hardware that runs all the VMs, security of this is very important

We might also want to rent some extra storage, in the form of block storage
Also object storage, where its stored in a key pair way like json files

Networking let's us connect to the service
Firewalls and Intrusion detection protects this
Load balancing helps to balance workloads

Nowadays fast to build system on cloud provider
But we put a lot of trust into them
Root access to our system, and a bunch of rando's systems running next to ours

Clients need to be able to trust CSP to provide security
CSP trusts and monitors clients to make sure they aren't being malicious, and dont abuse resources in a way that hurts other users

Confidential data such as healthcare data, financial data
Metadata like usage stats/patterns, don't want people to know when or what is going in and out and is being run
Side channel leakage is a problem as well

Integrity
Race conditions: exploits weaknesses in data caching
Say we're running paypal, a lot of servers used. Say someone connects with 1 phone and 1 laptop to different servers and try to send 2 100$ payments at once (100$ total in bank account)
Data cache needs to be consistent

Manipulation of block/object storage, can CSP make sure data stays untampered
Government can force this to occur
Integrity of VM Image, i.e. rootkits been installed?

Availability
Uptime of hypervisor and VMs
Durability of our data, backups and fires
Geolocation of data, people want all data in/out of certain places


Hypervisors
Low level software partitions hardware into multiple VMs
Trusted to isolate VMs from each other
Has root level access to each VM

How to detect a comprimised Hypervisor?
TPM (Trusted Platform Module)
Similar to the IoT device bootloader signing
Seperate chip, hashes the hypervisor code, this TPM checks before booting the hypervisor if its been comprimised

Firewalls let customers restrict access to/from their VMs
CSPs have their firewalls outside VMs, so attackers who comprimise a VM dont automatically get to change its firewall settings

Cryptography
Some to protect incoming data, some to protect stored data
Incoming messages protected with SSL/TLS
CSP servers have signed CA certs

At rest
No best practice yet
Amazon Object storage is encrypted and signed, block storage is PT
OpenStack is opposite, object storage cannot
Joyent have no encryption, dont trust us, do your own encryption

Networking
VMs give us an IP addr belonging to the CSP, if we fuck shit up and get it banned what happens?
Should not adversely affect next customer later
Defenses: monitor spoofed packets, blocking some outbound services (spam)

Information Leakage
Leakage channels: shared caches, storage channels, and covert channels
Cache timing exploits: running code on same processor as victim can use the shared cache as a timing channel to infer info about the data being used by computation by the victim
Mostly since CPU architecture was built to be used by 1 person at a time
Caches inside CPU are the vulnerable ones

2 phases: Prime and Probe
Prime Phase: fills shared cache with data, evicts all of victims data. This is in a specific way to evict everyones page.
Then victim executes code, which evicts our data's out of the cache
Probe Phase: tries to read their data back, times it to see if its been knocked out of cache or not

This is enough information over repeated tries in order to recover significant data like AES keys

Defenses: allocate memory such that no overlap in cache lines used by different customers (less memory overall) and different memory usage needs for different customers (not a good defense)
Allocate memory such that cache lines are pinned and cannot be evicted from cache

Covert Channels
Attacker comprimises a VM and covertly exfiltrates info without victim knowing
2-10 bits per second on cache based covert channels
100bps using memory bus
Stuff like changing wifi frequency or like changing timestamps on files

How to deal with Data Security?
Goal: want to prove with high probability that CSP has maintained integrity, availability and durability of our data
Solution: run a probabilistic algo, where customer make special queries on their data
If all are correct, then high probability that integrity, availability and durability of data
Audits also use like this spot checks

Proof of Retrival (POR) kinda like stack canaries
Customer encrypts file and randomly sets randomly valued check blocks called sentinels
These sentinels are indistinguishable from other file blocks due to encryption
Customer challenges the CSP by asking for a random collection of sentinel blocks
If a CSP has modified or deleted a substantial portion, then it will have modified a number of sentinels
Checksums are used for minute changes to be detected

Provable Data Possession (PDP)
Recall that RSA is multiplication based
If we have a value V, we have
Decrypt(Encrypt(V) * 2) = V * 2

Homomorphic (to multiplication) encryption avoids this, like PDP
PDP uses this encryption to combine multiple arbitrary file blocks (i.e. encrypted file blocks) and spits out a single value, which we can validate
Essentially, we store a fingerprint of the data, upload the encrypted data, then the CSP does work on the encrypted data, and sends back a small encrypted fingerprint which we can decrypt and verify


Review
SYN Flooding
Floods Open Connections and Ports

ARP poisoning is something local to a network (i.e. same subnet)

Are clients authenticated in SSL protocol? Optional
Server sends its certificate, and might request client certificate
Not necessary for web browsing, but useful for IoT devices

Covert Channel can comprimise a systems security when someone intentionally puts a side channel in. I.e. leak ssh keys or code signing keys through signalling methods that are not used for communication, i.e. file systems or system resources

Preimage resistance vs 2nd Pre-image resistance
Preimage is how resistant the hash to reversing, i.e. given CT how easy is it to find PT
2nd Preimage resistance is how easy it is to find a PT with the same hash
Collision resistance: whats the likelihood in a set of images that a pair collide

How is a signature generated in public key cryptography
Message M gets hashed to H(M), which is then encrypted with my private key, and is then attached to the message
Only I could do this
Recipient computes the hash of the message, decrypts signature with public key. Then compare

Signatures need to reference the thing theyre signing, usually a hash of the message in order to get a small standardized value to encrypt

BGP Border Gateway Protocol
Like ARP for big networks, what broke youtube for a few hours

Virus vs Worm: secret and slow, fast and furious

Kerberos the roles of authentication server and ticket granting server?
Authentication makes sure that the user is who they say they are, by password, MFA, biometric, etc. Gives us a token saying that the client really is you.
Ticket-granting takes in these token and a request to use a service, then it checks that we have access to the service and gives out tickets to use at say a printer or end services
The service trusts the authorization server trusts the authentication server
Nice clean division

Worms hit lists are clients to target, usually ones with high bandwidth and low network latency
Maybe in timezones where its the weekend or in the night

Rootkits hide its files by taking over user level application calls into the kernel (i.e. antivirus) and filters the trap calls
If you or the antivirus asks for a ls of a directory, rootkit will hide its own files
MITM attack on the file system




