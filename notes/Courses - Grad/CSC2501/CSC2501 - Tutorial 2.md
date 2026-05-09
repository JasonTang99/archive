---
course: "CSC2501"
title: "CSC2501 - Tutorial 2"
tags: [grad, tutorial]
---

Graph Based Dependency Parser

FIX the projectivity function according to the slides

Biaffine-attention Neural Dependency Parser
- Arc Scorer
- S is contextualized word embeddings
- 2 different MLPs applied
- DA - learned reps when dependents
- HA - learned reps when heads
- a_ij = DAi WA HAj + HAj bA
- Checks likelihood of the arc occuring (weighted by WA)
- Biased for how likely j is the head
- create the parameters manually
- softmax over ONLY a_i not a_ij
- Label Scorer
- Outputs a vector of scores over possible tags, so shapes of everything goes up a dimension

Arc uses 1 eigsum
Label uses 2 eigsum

Fix on each outgoing root edge and then run MST (n times)



  - # For each word, check that words in between it and its head do not
  - #   have a head outside of that range
  - # for i, head in enumerate(heads):
  - #     real_idx = i + 1
  - #     start_idx = min(real_idx, head)
  - #     end_idx = max(real_idx, head)
  - #     for j in range(start_idx + 1, end_idx):
  - #         if heads[j - 1] < start_idx or heads[j - 1] > end_idx:
  - #             projective = False
  - #             break


      - # Iterate through each sentence in the batch
  - for i, (head, length) in enumerate(zip(heads, lengths)):
      - # Check if there is more than one root
      - if torch.sum(head[:length] == 0) != 1:
          - tree_single_root[i] = False
          - continue

      - # Reduce head to length and prepend a 0 to account for ROOT
      - head = torch.cat((torch.zeros(1), head[:length])).to(torch.int64)

      - # Check if there is a cycle by going through the heads
      - for _ in range(length):
          - head = head.gather(0, head)
      - # If there is a non-zero index, there is a cycle
      - if torch.sum(head != 0) > 0:
          - tree_single_root[i] = False


# Helper function to find MSTs
# fixed_idx, if set, fixes an index to have ROOT as its head
def max_spanning_tree(arc_score, length, fixed_idx=None):
  - # Make a copy of the arc scores to modify
  - arc_score_clone = arc_score.clone()

  - # Setting a fixed_idx means only outgoing arcs from the fixed_idx
  - #   are considered since all words must descend from ROOT
  - # Keep track of fixed score to add back later
  - fixed_score = 0
  - if fixed_idx is not None:
      - fixed_score = arc_score_clone[fixed_idx, 0]
      - arc_score_clone[fixed_idx, :] = 0

  - # Get max score and argmax head for each word
  - best_in_edges_score, best_in_edges = torch.max(arc_score, dim=1)

  - # Subtract the best incoming edge score from the arc score
  - arc_score_clone -= best_in_edges_score.unsqueeze(1)

  - # Check if the best_in_edges is a valid tree
  - if is_single_root_tree(best_in_edges.unsqueeze(0), torch.tensor([length])):
      - return best_in_edges
  - else:
      - # If not, find the cycle
      - cycle = find_cycle(best_in_edges, length)
      - print(arc_score_clone)
      - print(cycle)

      - # Collapse the cycle
      - collapse_cycle(arc_score_clone, length, cycle)

      - # Recursively find the MST
      - # return max_spanning_tree(arc_score_clone, length, fixed_idx)


      - print("AAA")