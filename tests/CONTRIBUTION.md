# Todo Test Suite
## What I contributed:
For this project, I decided to create a comprehensive test suite that covered the main functions the todo CLI program.
I looked at the code and tried to understand the intention behind the code and implement test cases that covered
expected behavior, so at times this may conflict with what the functions are actually called for (ie. calling `list\_tasks`
looks like it expects a flattened list, though it may be called with a non-flattened list). A good test suite can help
prevent incorrect logic, and help find bugs.

## Process
The way I approached this work was to first examine the main project code. By looking at the implementation, I can try 
to reason out their intention for each function. Using the implied intention, I created tests for each function using pytest
and mocking when applicable.
There are two main areas not covered by my tests: `main()`, and `get\_args()`. 

## Challenges:
The biggest challenge for me was mocking interactions with write, load, and printing to the stdin. One way I solved this was 
by looking back at the previous examples we did in week 5 when we covered mocking. This helped me remember the general syntax
It is also hard to know whether I have sufficiently tested the code. Yes there is code coverage, but that doesn't guarantee
that the code is bug free.

## Learning
I learned that open source contribution isn't quite as scary or intimidating as it initially might seem. Yes there will be people
reviewing the code and ensuring that it is up to standard, but generally they aren't going to judge you and are happy to have
some extra eyes and hands to help.

## Future Work
One of the things that come to mind when brainstorming ways to improve the project would be having better documentation. When I
was trying to understand the code, it didn't have anyways of discerning how it was expecting to be used. This is partly due to
the inputs being not strict enough, but it also allows greater flexibility in how someone wants to use it. I think a general 
refactor to make it more clear what is expected would be helpful. I think adding a GUI would also help.
