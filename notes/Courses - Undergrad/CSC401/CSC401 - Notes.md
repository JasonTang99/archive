---
course: "CSC401"
title: "CSC401 - Notes"
tags: [undergrad, notes]
---

Extrinsic Evaluation: Utility of a language model determined in situ (in practice)
Intrinsic Evaluation: Estimate probability of corpus, adjust model parameters in order to maximize P(corpus)
Best model for a corpus is the one that assigns the highest probabilities to the corpus
MLE: \theta^* = argmax_\theta L_M(\theta|T), where L_M (\theta|T) = P_M(\theta) (T)
Perplexity: PP(C) = 2^-(\log_2 P(C) / ||C||) = P(C)^-1/||C||
If we have vocabulary V with ||V|| word types, and out LM is uniform: P(w) = 1/||V|| for all w in V
Then we get PP(C) = 2^-(log_2 (1/||V||)^||C|| / ||C||) = 2^-\log_2(1/||V||) = 2^log_2||v|| = ||V||
Perplexity measures sorta like a branching factor (lower perplexity = better model)

Spareseness: New words appear as we read new data, new bigrams appear even more often, and even more with new trigrams
Even if we see all unigrams, we still miss a lot of bigrams (Many are very frequent, some occur never)
Hapax legomena: words that only appear once in a corpus

Zipf's Law:
Frequency * rank is roughly constant, i.e. relatively inversely proportional

Mandelbrot talks shit and says not enough detail: f = P * (r+p)^-b
Fits data better

This happens because people imitate relative frequencies of words they hear, and new words appear infrequently

Smoothing
Less than 1 percent of possible bigrams are used in shakespearse plays, and we try to make a new play with one (very likely), then we have 0 percent likeliness
We can do this by getting more data, but we usually need too much.
We can estimate it with smoothing, moves some probability mass to the probability mass
Laplace Discounting (Add 1 to each before starting), need to add vocab size to denominator
This works because we no longer have 0 probabilities, and the more data we have, the closer we get.
But with little data, the probability mass of seen events drops significantly

Add-\delta smoothing
Instead of adding 1, add delta and normalize

We shouldn't adjust words uniformly, unseen words should look more like hapax legomena
Words steal probability from those ranked next to it

N_c number of N-grams that occur c times
Bins each word into its frequency
Gets rid of zeros by moving mass from c+1 words
Probability of unseen event is N_1 / N
Reestimate counts to be its neighbor, N1/N, N2/N1
If we can't steal the probability mass of neighbors, we get probability 0. So we just bin the counts or a linear interpolation
Treats all unseen events the same, we might also want to weight new bigrams with their unigrams (common words are more likely)

Katz Backoff, C(w_t-1, w_t) =
Simple Interpolation: combine trigram, bigram, unigrams
P(w_t | w_t-2 w_t-1) = lambda_1 P(w_t | w_
Absolute Discounting: Recursive Simple interpolation, with discount equal to 1 - \lambda
Kneser-Ney smoothing: Absolute Discounting, but replaces unigram model with new one.
Modified Kneser-Ney smoothing:

Interpolation and backoff both involve higher and lower order models
Only interpolation includes info from lower order models when higher models have non-zero counts

Chen Goodman Empirical Study of Smoothing Techniques

Need to know good turing and C*

LIWC copy features (144) from id*144 to (id+1)*144 - 1

Preprocessing prepares data and makes extraction easier

Sentiment Analysis
Detects Stress, Interest, Confusion, Lies, sarcasm, etc.
Used in detecting postive and negative feelings

Parts of Speech (PoS): Lexical Category or morphological class
Words grouped together according to their structural function in building sentences, i.e. Nouns, Verbs, Adjectives

Agreement
PoS agree in certain ways
Articles must agree with number of their noun
Verbs have to agree with their subject

PoS Tagging
Tags representing different PoS, mainly from Penn Treebank
Words are pronounced different depending on PoS

Use Naive Bayes and Softmax to make Parts of Speech tags
Binary Linear Decision Boundary, we can use Support Vector Machines to pick the best  boundary

If impossible to linearly seperate, then maximize error while minimizing error

Kernel trick: Use nonlinear functions to project data into higher dimensions and hope its linearly seperable

Information Gain: H(S) - \sum_children p(child) H(child)

NN p3 important

RNN
Feedback connections in its structure so it remembers the previous states, if only using feedforwards, the network only gets the immediately previous input
Parameters are shared

LSTM
Since gradient decays quickly over time in RNNs, we use lstm's where there are 4 learnable layers
Adds a cell state for capturing long term information, in addition to the hidden layers

Gates decide if information should be held in the cell state
Computed using a sigmoid

Forget Gate takes hidden state and input to compute how much information to forget (changing subject etc.)
Input Gate decides what to remember (uses tanh layer)
Combine these to modify the cell state

Output
Sigmoid the hidden state and pass through tanh in order to output and give next hidden state

Bidirectional LSTMs
Does it in other way

GRU Gated Recurrent Units
Combines Forget Input gates
Update and reset states

Deep Contextualized Representations
ELMo (Embedding from Language Models)
Processes entire sentence before giving the output

BERT Bidirectional Encoder Representation from Transformers
BERT is deeply bidirectional (all words are connected to each hidden state)
Mask the words in order to remove information about the word in order to truly predict the information

Other Applications are not on tests

Hidden Markov Models
Markov Assumption: probability of next word only depends on a fixed length input before our prediction
Arrows represent nonzero probabilities of transitioning from 1 state to another
Outbound arrows must add to 1
Defined by transition probabilities between states

Fundamental Tasks of HMMs
Given a model with parameters, how do we compute the likelihood of a particular observation sequence P(O, theta)
Given observations O, and model theta, how do we choose a state sequence that best explans the observation (Inference, guessing at the latent features)
Given large observations O, how do we choose best parameters theta that best explain the data (Need to guess unseen data)

For task 1, we compute partial results and DP to make computing P(O, theta) faster
Use a trellis of states vs time (2d array), element at i,t represents alpha_i (t) = probability of being in state i at time t after seeing all obsevations to that point
Each arrow is the transition probability times the emission probability
Computed left to right and top to bottom

Given a sentence, infer the POS tags
Viterbi algo:
delta: max over all past probs
phi is best possible previous state

Expectation Maximization
P(O; lambda) = sum lambda_i P_i(O)
Create latent states s such that P(s=i; lambda) = lambda_i

Rosetta Stone
Deciphering, learn correspondence between parallel languages
SVO: Subject Verb Object (English)
SOV: Subject Object Verb (Japanese)

Verb-framed: Direction of motion frames the verb
Satellite-framed: Direction of motion is outside the verb

Noisy Channel Analogy
Every language is another language encoded and with noise

Sentence Alignment
Since we need to consider that different languages can merge/divide/rearrange sentences when translating

Church's method
Want to match quadragraph's in graph

Melamed's method
LCS(A,B) is longest common subsequence of characters (with gaps) in words A and B
LCSR(A, B) = len(LCS(A,B)/max(length(A), length(B)))

Word Alignment Model
Simplifying assumption that every wrod in French maps to 1 English word
This includes IBM-1

Phrase-based translation
Alignments are nonempty contiguous spans of words that are 1-1
call each span indivisible
Name beads sequentially in english

Beam Search
Greedy but keep track of n possibilities and use heuristics

Neural Machine Translation
Discriminative E^* = argmax_E P(E|F)
Some NMT use noisy channel objective
Outperforms SMT by large margin

SMT marginalized out explicit arguments A
NMT does, uses Seq2Seq models, encodes F, decodes to E

BLEU: Precision is not enough
Unigram modelling makes candidates like "the the the ..." viable, solution is to limit frequencies of words appearing
Shorter sentences also are easier to not mess up, so we penalize with a brevity cost (at an exponentially decreasing cost with longer length)
Then multiply all the precisions over our n-grams (as well as additional caps for the issues mentioned above)
But don't optimize over BLEU, only test on it

Acoustics, Speech Production/Preception
Sound causes high pressure (compressions) and low pressure (rarefactions) in the air that propagates
Amplitude is degree of loudness (decibels)
Frequency is the number of cycles within a unit of time (hertz)
Can make up any sound by adding together many sin waves (fourier transform)

Short time windowing, since our vocal cords do not change drastically over the course of 10ms
Hamming eliminates the clipping at the boundaries
Euler's formula: e^ix = cos(x) + i sin(x)
Allows us to take Continuous signal x to a spectrum X(F) with an invertible and linear function
Need to turn continous into discrete space since computers can't integrate over continous numbers
Sampling is measured in hertz and is how many samples a second is taken
Nyquist rate: minimum rate to preserve highest frequency, should sample at about 2x the maximum frequency

Discrete fourier transform O(n log n)
Breaks down signal into the amplitudes of the frequecies
After we DFT all the windows, we now have a time series of frequencies
Lay them out into a 3D graph in order to make a spectrogram

Low/High pass filters remove the opposite frequencies
Band pass is a combination that focuses on a specific frequency range

Semivowels
Glides /w/ /y/
Liquid /r/ /l/

Affricates /jh/ /ch/ involve alveolar stop followed by fricative
Aspirant /h/ turbulence generated at the glottis

Pronounciations vary but with observed frequencies
Switchboard corpus is phonetically annotated database of speech
Speakers also tend to drop or change pronounciations for efficiency
Palatalization: conflation of phonemenes closer to the frontal palate "set your" -> "set cher"
Final d/t deletion: omission of alveolar plosives from ends of words

Human ears pick up sounds with basilar membrane covered in tiny hair-like nerves
Mel Scale, we are less sensitive to >1kHz frequencies, comes from mel which is a unit of pitch (equidistant in mels means perceptually equidistant)
Cochlear implants replace the basilar membranes

Speech Recognition
Speech is time variant (invariant within small window of time), fourier transform it into fourier dimension (amplitudes of frequencies)
To mimic response of human ear, we discretize the spectum into triangular band pass filters (Uniform spacing before 1kHz, log afterwards)
Source and Filter: acoustics of speech are produced by glottal pulse waveform that passes through a vocal tract that modifies the waves. We can seperate the source that allows us to better identify the vocal tract for phoneme recogniction. Use log to seperate the convolution of vocal tract from source
Cepstrum, log spectrum log X[z] is sum of log spectra of source and filter, cepstrum is spectrum of the log of the spectrum (with quefrency domain)
Mel-Frequency cepstral coefficients (MFCCs), in the old days used 13 cepstral coefficients, an overall energy of measure, and velocity/acceleration of first 14 dimensions
MFCCs are also very uncorrelated

Classifying Speech Sounds
Sounds can cluster, and we can use GMM's to group them
Different speakers have different clusterings of speech sounds

ASR
Speaking modes: isolated words vs continuous words
Speaking style: Read speech vs. spontaneous speech (the latter contains many stutterings and uhs and likes)
Enrolment: speaker-dependent (all data from 1 person) vs. speaker-independent
Vocabulary: number of words
Transducer: cell phone? noise-cancelling mic? garbage mic?

Speech is dynamic, changes over time
GMMs have no notion of order, sequence or time

CHMM: continuous HMM are similar to discrete ones but with continuous states
Can use GM for state output probabilities

If we have HMM for individual phomenes, we can do some additional work to stitch them together

HMMs are generative models, that encode knowledge of how output is generated
Train CHMMs with Baum-Welch (sorta like EM), the observation parameters are adjusted using GMM recipe earlier

Evaluating ASR accuracy
Word accuracy: #correct words/$reference words (if its correct, but hallucinated a bunch of other words, this still gives 100%
Word-error Rate WER:
substitution error -> 'shift' to 'ship'
deletion error -> 'hi world' to 'hi aaaaaaaaa world'
insertion error -> 'hi world' to 'world'

Levenshtein distance: DP approach, element i,j is partial error rate in order to align words i and j
First thing to do is fill first row and column from 0 to len - 1, look top, topleft and left, add errors according, then pick min of 3

Neural Speech Recognition
to obtain b_j(x) = p(x|Gamma_j) with a NN, we can use bayes rule to get b_j(x) = p(Gamma_j | x) * p(x) / p(Gamma_j) where we have everything but the first term
Still want HMM's to learn things over time, and softmax the NN output in order to get the probability distribution of the states

neural network good

NN are trained at the frame level, so we still need MFCC's and our preprocessing
Need to map output phonemes from our outputs and group them together to create actual words recognized, CTC uses a blank token epsilon as a placeholder

Given the softmaxed outputs of the letters/epsilon, we can take the top k paths and pick the best possible one (beam search)
Use DP to store precomputed values

Other approach
Get word boundaries, train word/characters and acoustics similarly

State of the art
Deep Speech: CNN > RNN, convolving over snippets of the spectrogram, then uses a bidirectional RNN at the end

Speaker Aware Training
Learn acoustic features augmented with speaker vectors (learns accents, lisps, irregularities)


