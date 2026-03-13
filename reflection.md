# 💭 Reflection: Game Glitch Investigator

Answer each question in 3 to 5 sentences. Be specific and honest about what actually happened while you worked. This is about your process, not trying to sound perfect.

## 1. What was broken when you started?

- The error message kept saying "GO HIGHER", even when the number was lower than the secret. I would expect GO LOWER instead
- Game accepted negative numbers even though it strictly states guessing is between 1-100. It should have displayed an error message and not considered it a guess
- The message being displayed seems to be inverse of what it is supposed to display. I would expect GO LOWER if the guesss is higher than the actual and vice versa.


---

## 2. How did you use AI as a teammate?

- Which AI tools did you use on this project (for example: ChatGPT, Gemini, Copilot)?
 
 I used claudeAI.

- Give one example of an AI suggestion that was correct (including what the AI suggested and how you verified the result).

The AI suggested that we include low and high as parameters to be able to check for negative numbers and it was correct.

- Give one example of an AI suggestion that was incorrect or misleading (including what the AI suggested and how you verified the result).

At some point it suggested not moving the logic from app to logic.utils as the best option and I did it because it was better for the code readability and organization to remove logic from app.py

---

## 3. Debugging and testing your fixes

- How did you decide whether a bug was really fixed? 
I would either manually test it on the game running live or would write test cases for it and see if they run

- Describe at least one test you ran (manual or using pytest)  and what it showed you about your code.

I used pytest and manual testing to test the negative number throwing an error and returning it to the UI. When it passed I knew the code was working
  
- Did AI help you design or understand any tests? How? 

Yes for the pre-existing tests, AI helped me understand how they worked and the logic behind the code I was testing for. I had to change them a little bit after moving the logic from app to logic_utils

---

## 4. What did you learn about Streamlit and state?

- In your own words, explain why the secret number kept changing in the original app.
- How would you explain Streamlit "reruns" and session state to a friend who has never used Streamlit?
- What change did you make that finally gave the game a stable secret number?

---

## 5. Looking ahead: your developer habits

- What is one habit or strategy from this project that you want to reuse in future labs or projects?
  - This could be a testing habit, a prompting strategy, or a way you used Git.
- What is one thing you would do differently next time you work with AI on a coding task?
- In one or two sentences, describe how this project changed the way you think about AI generated code.
