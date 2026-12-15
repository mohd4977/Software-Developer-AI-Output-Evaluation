"""
single rating: score one response on each dimension of a rubric, usually on a 1-5 or
               or 1-7 scale.

A vs B comparison: say which of two responses is better, by how much and why.

Rewrite: write the ideal response yourself.

Rubric or task writing: create prompts that are hard for the model, and the 
                  grading criteria to go with them.

Agent or artifact review: judge a multi-step tool-using run, or a file the AI produced
                          (a doc, a spreadsheet, code).

the method:
Before you read the response, turn the prompt into a checklist, Include the explicit 
                requirements what it litteraly asks and the implicit ones edge cases
                the language version it implies
Check dont eyebsll
Classify each problem severity

biases to watch for in yourself:
 - length bias: rating longer answers higher
 - confidence: trusting a fluent
 - Formatting bias: rewarding headers and polish
 - Overreach penalizing a response for things the propmt never asked for
  

"""